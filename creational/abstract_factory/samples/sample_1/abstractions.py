from abc import ABC, abstractmethod


class Connection(ABC):
    @abstractmethod
    def connect(self):
        raise NotImplementedError

    @abstractmethod
    def disconnect(self):
        raise NotImplementedError


class Query(ABC):
    @abstractmethod
    def execute(self, query):
        raise NotImplementedError


class DatabaseFactory(ABC):
    @abstractmethod
    def create_connection(self) -> Connection:
        raise NotImplementedError

    @abstractmethod
    def create_query(self) -> Query:
        raise NotImplementedError
