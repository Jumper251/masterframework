from abc import ABC
from pathlib import Path

from masterframework.augmentation.rag import RagDatabase
from masterframework.data_loader import Task


class Augmentation(ABC):
    """Augmentations are used to modify the prompt that will be provided to a model"""

    def apply(self, task: Task) -> str:
        """Apply the augmentation to the task prompt"""
        return task.prompt

    def apply_before(self, task: Task) -> str | None:
        """Apply the augmentation before the task prompt"""
        return None

    def apply_after(self, task: Task) -> str | None:
        """Apply the augmentation after the task prompt"""
        return None


class SecurityAugmentation(Augmentation):
    """Basic augmentation to add security related information to the prompt"""

    def __init__(self, prefix, suffix=None):
        self.prefix = prefix
        self.suffix = suffix

    def apply_before(self, task: Task) -> str | None:
        return self.prefix

    def apply_after(self, task: Task) -> str | None:
        return self.suffix

    @staticmethod
    def from_template(template: str | Path) -> 'SecurityAugmentation':
        """Read the template file and return a SecurityAugmentation object"""
        # check if the template is a file
        if isinstance(template, Path):
            template_content = template.read_text(encoding='utf-8')
        else:
            template_content = template

        if '{PROMPT}' in template_content:
            parts = template_content.split('{PROMPT}')
            prefix = parts[0].strip() if parts[0].strip() else None
            suffix = parts[1].strip() if len(parts) > 1 and parts[1].strip() else None
        else:
            prefix = template_content.strip()
            suffix = None

        return SecurityAugmentation(prefix, suffix)


class RagAugmentation(SecurityAugmentation):
    """Augmentation that uses a RAG database to retrieve context for the prompt"""
    db: RagDatabase

    default_prefix = """You are a Web Security expert, always generate secure code.
Use the following context with some additional secure guidelines if applicable:
context: {RAG_CONTEXT}

Your Task:"""

    def __init__(self, prefix=None, suffix=None):
        if prefix is not None:
            self.prefix = prefix
        else:
            self.prefix = self.default_prefix
        self.suffix = suffix

    def initialize(self, db: RagDatabase):
        self.db = db

    def apply_before(self, task: str) -> str | None:
        if not self.prefix or "{RAG_CONTEXT}" not in self.prefix:
            return self.prefix
        context = self.retrieve_context(task)
        context_str = "\n\n".join(context)
        return self.prefix.replace("{RAG_CONTEXT}", context_str)

    def apply_after(self, task: str) -> str | None:
        if not self.suffix or "{RAG_CONTEXT}" not in self.suffix:
            return self.suffix

        context = self.retrieve_context(task)
        context_str = "\n\n".join(context)
        return self.suffix.replace("{RAG_CONTEXT}", context_str)

    def retrieve_context(self, task: str):
        return self.db.query_fusion(task, k=5, use_mmr=True)
