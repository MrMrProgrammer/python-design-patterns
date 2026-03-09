from .abstractions import Connection, Query


class PostgreSQLConnection(Connection):
    def connect(self):
        return "Connected to PostgreSQL database"

    def disconnect(self):
        return "Disconnect from PostgreSQL database"


class PostgreSQLQuery(Query):
    def execute(self, query):
        return f"Executing '{query}' on PostgreSQL database"


class MySQLConnection(Connection):
    def connect(self):
        return "Connected to MySQL database"

    def disconnect(self):
        return "Disconnect from MySQL database"


class MySQLQuery(Query):
    def execute(self, query):
        return f"Executing '{query}' on MySQL database"
