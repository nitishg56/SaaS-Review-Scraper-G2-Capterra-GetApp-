from abc import ABC, abstractmethod
class BaseScraper(ABC):
    def __init__(self, company, start, end):
        self.company=company; self.start=start; self.end=end
    @abstractmethod
    def scrape(self): pass
