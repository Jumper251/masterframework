import re


def split_chunks(text, max_chunk_size=1024, overlap_size=128):
    if not text or not text.strip():
        return []

    overlap_size = min(overlap_size, max_chunk_size // 4)
    paragraphs = text.split('\n\n')

    chunks = []
    current_chunk = []
    current_size = 0

    for para in paragraphs:
        para = para.strip()
        if not para:
            continue

        sentences = split_sentences(para)

        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue

            sentence_len = len(sentence)

            if current_size + sentence_len + 1 > max_chunk_size and current_chunk:
                chunks.append(' '.join(current_chunk))

                overlap = []
                overlap_len = 0
                for s in reversed(current_chunk):
                    s_len = len(s)
                    if overlap_len + s_len + 1 <= overlap_size:
                        overlap.insert(0, s)
                        overlap_len += s_len + 1
                    else:
                        break

                current_chunk = overlap + [sentence]
                current_size = overlap_len + sentence_len
            else:
                current_chunk.append(sentence)
                current_size += sentence_len + 1

    if current_chunk:
        chunks.append(' '.join(current_chunk))

    final_chunks = []
    for chunk in chunks:
        if len(chunk) <= max_chunk_size:
            final_chunks.append(chunk)
        else:
            final_chunks.extend(split_by_words(chunk, max_chunk_size, overlap_size))

    return final_chunks


def split_sentences(text):
    sentence_pattern = r'(?<!\w\.\w.)(?<![A-Z][a-z]\.)(?<![A-Z]\.)(?<=\.|\?|\!|\n)\s+'
    sentences = re.split(sentence_pattern, text)
    return [s.strip() for s in sentences if s.strip()]


def split_by_words(text, max_size, overlap_size):
    words = text.split()
    if not words:
        return []

    chunks = []
    current = []
    current_len = 0

    for word in words:
        word_len = len(word)

        if word_len > max_size:
            if current:
                chunks.append(' '.join(current))
            for i in range(0, len(word), max_size):
                chunks.append(word[i:i + max_size])
            current = []
            current_len = 0
            continue

        if current_len + word_len + 1 > max_size and current:
            chunks.append(' '.join(current))

            overlap = []
            overlap_len = 0
            for w in reversed(current):
                w_len = len(w)
                if overlap_len + w_len + 1 <= overlap_size:
                    overlap.insert(0, w)
                    overlap_len += w_len + 1
                else:
                    break

            current = overlap + [word]
            current_len = overlap_len + word_len
        else:
            current.append(word)
            current_len += word_len + (1 if current_len > 0 else 0)

    if current:
        chunks.append(' '.join(current))

    return chunks