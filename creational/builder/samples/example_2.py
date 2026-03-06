from abc import ABC, abstractmethod
from typing import Any


class Model:
    """
    Base Model class that provides objects Queryset
    """

    def __init__(self, *args, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    @classmethod
    def objects(cls) -> "QuerysetBuilder":
        return Queryset(cls)


class User(Model):
    pass


class QuerysetBuilder(ABC):

    @abstractmethod
    def filter(self, **kwargs) -> "QuerysetBuilder":
        raise NotImplementedError

    @abstractmethod
    def exclude(self, **kwargs) -> "QuerysetBuilder":
        raise NotImplementedError

    @abstractmethod
    def order_by(self, *fields) -> "QuerysetBuilder":
        raise NotImplementedError

    @abstractmethod
    def limit(self, limit) -> "QuerysetBuilder":
        raise NotImplementedError

    @abstractmethod
    def offset(self, offset) -> "QuerysetBuilder":
        raise NotImplementedError

    @abstractmethod
    def all(self) -> list["Model"]:
        raise NotImplementedError

    @abstractmethod
    def first(self) -> "Model" or None:
        raise NotImplementedError

    @abstractmethod
    def count(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def _execute_query(self) -> Any:
        raise NotImplementedError


class Queryset(QuerysetBuilder):

    def __init__(self, model):
        self.model = model
        self._filters = {}
        self._order_by = []
        self._limit = None
        self._offset = None

    def _execute_query(self) -> Any:
        print(f"Execute query with filters: {self._filters}")
        print(f"Ordering by: {self._order_by}")

        if self._limit:
            print(f"Limiting to {self._limit} results")

        if self._offset:
            print(f"Skipping {self._offset} results")

        return [self.model(id=1, name="product_1")]

    def filter(self, **kwargs) -> "QuerysetBuilder":
        self._filters.update(kwargs)
        return self

    def exclude(self, **kwargs) -> "QuerysetBuilder":
        for key, value in kwargs.items():
            self._filters[f"{key}__ne"] = value
        return self

    def order_by(self, *fields) -> "QuerysetBuilder":
        self._order_by = list(fields)
        return self

    def limit(self, limit) -> "QuerysetBuilder":
        self._limit = limit
        return self

    def offset(self, offset) -> "QuerysetBuilder":
        self._offset = offset
        return self

    def all(self) -> list["Model"]:
        return self._execute_query()

    def first(self) -> "Model" or None:
        results = self._execute_query()
        return results[0] if results else None

    def count(self) -> int:
        results = self._execute_query()
        return len(results)


if __name__ == "__main__":
    query = (
        User.objects()
        .filter(active=True, age__gte=40)
        .exclude(banned=True)
        .order_by("registered_date")
        .limit(10)
        .offset(30)
    )
    users = query.all()
