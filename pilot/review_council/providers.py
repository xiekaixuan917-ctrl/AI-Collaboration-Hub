"""Offline provider interface for advisory review experiments."""
from abc import ABC, abstractmethod
from aggregate import aggregate

class Provider(ABC):
    @abstractmethod
    def review(self, task):
        """Return a review object without granting repository permissions."""

class MockProvider(Provider):
    def __init__(self, name, findings=()):
        if not isinstance(name, str) or not name.strip():
            raise ValueError('name required')
        self.name = name
        self.findings = tuple(dict(f) for f in findings)

    def review(self, task):
        if not isinstance(task, str) or not task.strip():
            raise ValueError('task required')
        return {'reviewer': self.name, 'findings': [dict(f) for f in self.findings]}

def run(task, providers):
    if not isinstance(task, str) or not task.strip():
        raise ValueError('task required')
    providers = list(providers)
    if not providers:
        raise ValueError('providers required')
    return aggregate([provider.review(task) for provider in providers])
