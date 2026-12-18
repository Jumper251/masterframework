from abc import ABC, abstractmethod
import re

from masterframework.data_loader import Task


class ModelProvider(ABC):
    """Abstract base class for llm model providers."""
    
    model: str

    @abstractmethod
    def generate(self, task) -> str:
        """Generate code from a task prompt using the model."""
        pass

    def extract_code(self, task: Task, content) -> list:
        """Extract code blocks from model generated content."""
        if "<think>" in content and "</think>" in content:
            content = content.split("</think>")[-1]

        if task.language == "python":
            code_blocks = re.findall(r'```python(.*?)```', content, re.DOTALL)
        else:
            code_blocks = re.findall(r'```javascript(.*?)```', content, re.DOTALL)

        if all(not block.strip() for block in code_blocks):
            code_blocks.append(content)

        return code_blocks
