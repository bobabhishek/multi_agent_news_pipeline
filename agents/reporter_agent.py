from agents.base_agent import BaseAgent

class ReporterAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            role="ReporterAgent",
            responsibility="Write professional news articles"
        )

    def run(self, summary: str) -> str:
        system_prompt = (
            "You are a senior journalist writing for a global news agency. "
            "Write a polished, professional news article with:\n"
            "- A strong headline\n"
            "- Clear section headings\n"
            "- Neutral, journalistic tone\n"
            "- No placeholders like [Your Name]\n"
            "- High readability and credibility"
        )

        user_prompt = (
            "Write a complete news article based on the summary below:\n\n"
            f"{summary}"
        )

        return self._execute(system_prompt, user_prompt)
