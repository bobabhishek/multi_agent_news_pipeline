import time
from services.azure_openai_service import AzureOpenAIService
from utils.logger import get_logger

class BaseAgent:
    def __init__(self, role: str, responsibility: str):
        self.role = role
        self.responsibility = responsibility
        self.llm = AzureOpenAIService()
        self.logger = get_logger(self.role)

    def run(self, input_data: str) -> str:
        raise NotImplementedError("Each agent must implement run()")

    def _execute(self, system_prompt: str, user_prompt: str) -> str:
        self.logger.info("Started execution")
        start = time.time()

        try:
            output = self.llm.generate(system_prompt, user_prompt)
            self.logger.info(f"Completed in {round(time.time() - start, 2)}s")
            return output
        except Exception as e:
            self.logger.error(f"Execution failed: {str(e)}")
            raise
