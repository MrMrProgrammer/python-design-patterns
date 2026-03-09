from creational.abstract_factory.samples.sample_1.factories import \
    get_database_factory

if __name__ == "__main__":
    db_name = input("Enter database name: ")
    database_factory = get_database_factory(db_name=db_name)
    db_connection = database_factory.create_connection()
    db_query = database_factory.create_query()

    print(db_connection.connect())
    print(db_query.execute('SELECT * FROM products'))
    print(db_connection.disconnect())
