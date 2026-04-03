from behavioral.interpreter.samples.sample_1.context import DbContext
from behavioral.interpreter.samples.sample_1.expressions import (Query, Select,
                                                                 Where)

if __name__ == "__main__":
    data = [
        {"name": "ali", "age": 25},
        {"name": "mohammad", "age": 30},
        {"name": "sara", "age": 28},
        {"name": "reza", "age": 17},
    ]

    context = DbContext(data)

    query = Query(
        select=Select("name"),
        where=Where(lambda row: row["age"] >= 25)
    )

    result = query.interpret(context)
    print(result)
