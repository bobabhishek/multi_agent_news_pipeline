from agents.base_agent import BaseAgent

class ResearchAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            role="ResearchAgent",
            responsibility="Collect verified factual information"
        )

    def run(self, topic: str) -> str:
        system_prompt = "You are a senior research analyst in a newsroom."
        user_prompt = f"Research and collect verified facts on:\n{topic}"
        return self._execute(system_prompt, user_prompt)
