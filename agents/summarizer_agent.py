from agents.base_agent import BaseAgent

class SummarizerAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            role="SummarizerAgent",
            responsibility="Condense information and remove noise"
        )

    def run(self, research_content: str) -> str:
        system_prompt = "You are an expert content summarizer."
        user_prompt = f"Summarize the following content:\n{research_content}"
        return self._execute(system_prompt, user_prompt)
