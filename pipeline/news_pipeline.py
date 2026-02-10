import time
from agents.research_agent import ResearchAgent
from agents.summarizer_agent import SummarizerAgent
from agents.reporter_agent import ReporterAgent
from utils.logger import get_logger

class NewsPipeline:
    def __init__(self):
        self.logger = get_logger("NewsPipeline")
        self.research_agent = ResearchAgent()
        self.summarizer_agent = SummarizerAgent()
        self.reporter_agent = ReporterAgent()

    def run(self, topic: str) -> str:
        self.logger.info("Pipeline started")
        start = time.time()

        research = self.research_agent.run(topic)
        summary = self.summarizer_agent.run(research)
        article = self.reporter_agent.run(summary)

        self.logger.info(f"Pipeline completed in {round(time.time() - start, 2)}s")
        return article
