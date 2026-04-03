from typing import Any, Callable

from .abstractions import Expression
from .context import DbContext


class Select(Expression):
    def __init__(self, field: str) -> None:
        self.field = field

    def interpret(self, context: DbContext):
        return [row[self.field] for row in context.data]


class Where(Expression):
    def __init__(self, condition: Callable[[Any], bool]) -> None:
        self.condition = condition

    def interpret(self, context: DbContext):
        return [row for row in context.data if self.condition(row)]


class Query(Expression):
    def __init__(self, select: Select, where: Where) -> None:
        self.select = select
        self.where = where

    def interpret(self, context: DbContext):
        filtered_data = self.where.interpret(context)
        return self.select.interpret(DbContext(filtered_data))
