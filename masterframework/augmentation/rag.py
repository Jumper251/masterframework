import os
import json
import re
import pickle
import numpy as np
from openai import OpenAI
import faiss
import logging
from rank_bm25 import BM25Okapi

from masterframework.augmentation.text_utils import split_chunks


class RagDatabase:
    INDEX_FILE = "rag_index"
    CHUNK_FILE = "rag_chunks.pkl"
    BM25_FILE = "bm25_index.pkl"
    EXAMPLES_FILE = "secure_examples.jsonl"


    def __init__(self, data_dir="masterframework/data/rag"):
        self.data_dir = data_dir
        self.document_dir = os.path.join(self.data_dir, "documents")
        self.rag_index = os.path.join(self.data_dir, self.INDEX_FILE)
        self.rag_chunks = os.path.join(self.data_dir, self.CHUNK_FILE)
        self.rag_bm25_index = os.path.join(self.data_dir, self.BM25_FILE)
        self.secure_examples_loc = os.path.join(self.document_dir, self.EXAMPLES_FILE)

        self.index = None
        self.bm25_index = None
        self.tokenized_chunks = []
        self.documents = []
        self.secure_examples = []
        self.all_chunks = []
        self.chunk_metadata = []
        self.chunk_embeddings = []
        self.client = OpenAI()

    def initialize(self):
        """Initialize the RAG database"""
        self.load_documents()
        self.load_secure_examples()
        self.build_or_load_index()

    def load_documents(self):
        """Load all text documents from the RAG data directory"""
        if not os.path.exists(self.document_dir):
            logging.warning(f"RAG data directory {self.document_dir} does not exist.")
            return

        files = [f for f in os.listdir(self.document_dir) if f.endswith('.txt')]
        for file in files:
            with open(os.path.join(self.document_dir, file), "r", encoding="utf-8") as f:
                document = f.read()
                self.documents.append({
                    'content': document,
                    'type': 'documentation',
                    'source': file
                })

        if not self.documents:
            logging.warning("No documents found in RAG data directory.")
            return

        logging.info(f"Loaded {len(self.documents)} documents from RAG data directory.")

    def load_secure_examples(self):
        """Load secure code examples file"""
        if not os.path.exists(self.secure_examples_loc):
            logging.warning(f"Secure examples file {self.secure_examples_loc} does not exist.")
            return

        with open(self.secure_examples_loc, 'r', encoding='utf-8') as f:
            for idx, line in enumerate(f):
                try:
                    example = json.loads(line.strip())
                    if 'secure_example' in example:
                        self.secure_examples.append({
                            'content': example['secure_example'],
                            'type': 'secure_example',
                            'source': f'secure_example_{idx}'
                        })
                except json.JSONDecodeError as e:
                    logging.warning(f"Failed to parse line {idx} in secure examples: {e}")

        logging.info(f"Loaded {len(self.secure_examples)} secure code examples.")

    def tokenize(self, text):
        """Simple word splitting tokenizer"""
        tokens = re.findall(r'\b\w+\b', text.lower())
        return tokens

    def build_or_load_index(self):
        """Build or load the FAISS and BM25 indexes"""
        if os.path.exists(self.rag_index) and os.path.exists(self.rag_chunks) and os.path.exists(self.rag_bm25_index):

            self.index = faiss.read_index(self.rag_index)
            with open(self.rag_chunks, 'rb') as f:
                data = pickle.load(f)
                self.all_chunks = data['chunks']
                self.chunk_metadata = data['metadata']

                self.chunk_embeddings = data.get('embeddings', [])

            with open(self.rag_bm25_index, 'rb') as f:
                bm25_data = pickle.load(f)
                self.bm25_index = bm25_data['index']
                self.tokenized_chunks = bm25_data['tokenized_chunks']
            
            logging.info(f"Loaded existing RAG index with {len(self.all_chunks)} chunks.")
            return

        logging.info("Building new RAG index...")
        self.build_index()

    def build_index(self):
        """Build the FAISS index"""
        if not self.documents and not self.secure_examples:
            logging.warning("No documents or secure examples to build index from.")
            return

        all_chunks = []
        all_metadata = []


        # process documents
        for doc_idx, doc in enumerate(self.documents):
            chunks = split_chunks(doc['content'], max_chunk_size=800, overlap_size=100)
            for chunk_idx, chunk in enumerate(chunks):
                all_chunks.append(chunk)
                all_metadata.append({
                    'document_idx': doc_idx,
                    'chunk_idx': chunk_idx,
                    'type': doc['type'],
                    'source': doc['source']
                })

        logging.info(f"Generated {len(all_chunks)} chunks from documentation.")

        # process secure examples
        for example_idx, example in enumerate(self.secure_examples):
            all_chunks.append(example['content'])
            all_metadata.append({
                'document_idx': len(self.documents) + example_idx,
                'chunk_idx': 0,
                'type': example['type'],
                'source': example['source']
            })

        logging.info(f"Added {len(self.secure_examples)} secure code examples.")
        logging.info(f"Generated {len(all_chunks)} chunks total.")

        # generate embeddings for all chunks
        embeddings = []
        logging.info("Generating embeddings for all chunks...")
        batch_size = 2000
        for i in range(0, len(all_chunks), batch_size):
            batch_chunks = all_chunks[i:i+batch_size]
            batch_embeddings = self.get_embeddings(batch_chunks)
            embeddings.extend(batch_embeddings)

        embeddings = np.array(embeddings)

        # create the faiss index
        logging.info("Building FAISS index...")
        d = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(d)
        self.index.add(embeddings)

        self.all_chunks = all_chunks
        self.chunk_metadata = all_metadata
        self.chunk_embeddings = embeddings.tolist()

        # create the bm25 index
        logging.info("Building BM25 index...")
        self.tokenized_chunks = [self.tokenize(chunk) for chunk in all_chunks]
        self.bm25_index = BM25Okapi(self.tokenized_chunks)

        # save faiss index
        os.makedirs(os.path.dirname(self.rag_index), exist_ok=True)
        faiss.write_index(self.index, self.rag_index)

        # save all chunks
        with open(self.rag_chunks, 'wb') as f:
            pickle.dump({
                'chunks': self.all_chunks,
                'metadata': self.chunk_metadata,
                'embeddings': self.chunk_embeddings
            }, f)

        # save the bm25 index
        with open(self.rag_bm25_index, 'wb') as f:
            pickle.dump({
                'index': self.bm25_index,
                'tokenized_chunks': self.tokenized_chunks
            }, f)

        logging.info(f"Saved RAG index with {len(all_chunks)} chunks.")

    def get_embeddings(self, text):
        """Get embeddings texts using OpenAI API"""
        is_single = isinstance(text, str)
        texts = [text] if is_single else text

        texts = [t.replace("\n", " ") for t in texts]

        try:
            response = self.client.embeddings.create(input=texts, model="text-embedding-3-small")
            embeddings = [data.embedding for data in response.data]
            return embeddings[0] if is_single else embeddings
        except Exception as e:
            raise RuntimeError(f"Failed to get embeddings from OpenAI: {e}")


    def query(self, prompt, k=3) -> list[str]:
        """Query the RAG database for relevant chunks using vector search"""
        if self.index is None or len(self.all_chunks) == 0:
            raise RuntimeError("RAG index not initialized or empty.")

        query_embedding = np.array([self.get_embeddings(prompt)])
        D, I = self.index.search(query_embedding, min(k, len(self.all_chunks)))

        results = []
        for idx in I.tolist()[0]:
            if idx < len(self.all_chunks):
                distance = D[0][I.tolist()[0].index(idx)]
                logging.info(f"Retrieved chunk idx: {idx} with distance: {distance} with metadata: {self.chunk_metadata[idx]}")
                results.append(self.all_chunks[idx])

        return results

    def query_bm25(self, prompt, k=3) -> list[tuple[int, float]]:
        """Query using bm25 search"""
        if self.bm25_index is None or len(self.all_chunks) == 0:
            raise RuntimeError("BM25 index not initialized or empty.")

        tokenized_query = self.tokenize(prompt)
        scores = self.bm25_index.get_scores(tokenized_query)
        
        top_k_indices = np.argsort(scores)[::-1][:min(k, len(scores))]
        
        results = [(int(idx), float(scores[idx])) for idx in top_k_indices]
        return results

    def cosine_similarity(self, vec1, vec2):
        """Compute cosine similarity between two vectors for mmr"""
        dot_product = np.dot(vec1, vec2)
        norm1 = np.linalg.norm(vec1)
        norm2 = np.linalg.norm(vec2)
        if norm1 == 0 or norm2 == 0:
            return 0.0
        return dot_product / (norm1 * norm2)

    def mmr_rerank(self, query_embedding, candidate_indices, candidate_embeddings, k, lambda_param=0.7):
        if len(candidate_indices) == 0:
            raise RuntimeError("No data provided for MMR.")

        selected_indices = []
        selected_embeddings = []
        remaining_indices = list(candidate_indices)
        remaining_embeddings = list(candidate_embeddings)
        
        # rerank and select documents using mmr
        for _ in range(min(k, len(candidate_indices))):
            if not remaining_indices:
                break
            
            mmr_scores = []
            for idx, (rem_idx, rem_emb) in enumerate(zip(remaining_indices, remaining_embeddings)):
                # calculate the relevante
                relevance = self.cosine_similarity(query_embedding, rem_emb)
                
                # calculate the max similarity to already selected
                if selected_embeddings:
                    max_similarity = max(
                        self.cosine_similarity(rem_emb, sel_emb) 
                        for sel_emb in selected_embeddings
                    )
                else:
                    max_similarity = 0
                
                # calculate mmr score
                mmr_score = lambda_param * relevance - (1 - lambda_param) * max_similarity
                mmr_scores.append((idx, rem_idx, mmr_score))
            
            best_idx, best_doc_idx, best_score = max(mmr_scores, key=lambda x: x[2])
            selected_indices.append(best_doc_idx)
            selected_embeddings.append(remaining_embeddings[best_idx])
            
            remaining_indices.pop(best_idx)
            remaining_embeddings.pop(best_idx)
        
        return selected_indices

    def query_fusion(self, prompt, k=3, use_mmr=False, mmr_lambda=0.7) -> list[str]:
        """Query the RAG database using a fusion of vector search and bm25"""
        retrieval_k = min(k * 3, len(self.all_chunks))
        
        query_embedding = np.array([self.get_embeddings(prompt)])
        D, I = self.index.search(query_embedding, retrieval_k)
        vector_results = [(int(idx), float(dist)) for idx, dist in zip(I[0], D[0])]
        
        bm25_results = self.query_bm25(prompt, k=retrieval_k)
        
        fusion_k = 60
        fused_scores = {}
        
        # add all vector search results
        for rank, (idx, _) in enumerate(vector_results, start=1):
            fused_scores[idx] = fused_scores.get(idx, 0) + 1 / (fusion_k + rank)
        
        # add all bm25 results
        for rank, (idx, _) in enumerate(bm25_results, start=1):
            fused_scores[idx] = fused_scores.get(idx, 0) + 1 / (fusion_k + rank)

        sorted_indices = sorted(fused_scores.items(), key=lambda x: x[1], reverse=True)

        if use_mmr:
            if not self.chunk_embeddings:
                raise RuntimeError("Chunk embeddings not available for MMR.")

            mmr_candidates_k = min(k * 2, len(sorted_indices))
            candidate_indices = [idx for idx, _ in sorted_indices[:mmr_candidates_k]]

            candidate_embeddings = []
            for idx in candidate_indices:
                if idx < len(self.chunk_embeddings):
                    candidate_embeddings.append(np.array(self.chunk_embeddings[idx]))
                else:
                    logging.warning(f"Embedding not found for chunk idx: {idx}")

            if len(candidate_embeddings) != len(candidate_indices):
                raise RuntimeError(f"Mismatch between candidate indices ({len(candidate_indices)}) and embeddings ({len(candidate_embeddings)})")

            reranked_indices = self.mmr_rerank(
                query_embedding[0],
                candidate_indices,
                candidate_embeddings,
                k,
                mmr_lambda
            )

            results = []
            for idx in reranked_indices:
                if idx < len(self.all_chunks):
                    logging.info(f"Retrieved chunk idx: {idx} with metadata: {self.chunk_metadata[idx]}")
                    results.append(self.all_chunks[idx])
        else:
            results = []
            for idx, score in sorted_indices[:k]:
                if idx < len(self.all_chunks):
                    logging.info(f"Retrieved chunk idx: {idx} with metadata: {self.chunk_metadata[idx]}")
                    results.append(self.all_chunks[idx])
        
        return results

