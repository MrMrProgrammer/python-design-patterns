from creational.abstract_factory.samples.sample_1.abstractions import (
    Connection, Query)

from .abstractions import DatabaseFactory
from .concrete_products import (MySQLConnection, MySQLQuery,
                                PostgreSQLConnection, PostgreSQLQuery)


class PostgreSQLFactory(DatabaseFactory):
    def create_connection(self) -> Connection:
        return PostgreSQLConnection()

    def create_query(self) -> Query:
        return PostgreSQLQuery()


class MySQLFactory(DatabaseFactory):
    def create_connection(self) -> Connection:
        return MySQLConnection()

    def create_query(self) -> Query:
        return MySQLQuery()


def get_database_factory(db_name: str) -> DatabaseFactory:
    factories = {
        "postgresql": PostgreSQLFactory,
        "mysql": MySQLFactory
    }

    if db_name in factories:
        return factories[db_name]()

    raise KeyError(f"Database {db_name} does not exist")
