from behavioral.interpreter.samples.sample_2.abstractions import Expression
from behavioral.interpreter.samples.sample_2.commands import (DisableCommand,
                                                              EnableCommand,
                                                              SetCommand)
from behavioral.interpreter.samples.sample_2.context import \
    ConfigurationContext


def parse_configuration(configs: list[str]) -> list[Expression]:
    expressions = []

    for line in configs:
        tokens = line.split()
        command = tokens[0]

        match command:
            case "set":
                expressions.append(SetCommand(tokens[1], tokens[2]))

            case "enable":
                expressions.append(EnableCommand(tokens[1]))

            case "disable":
                expressions.append(DisableCommand(tokens[1]))

    return expressions


if __name__ == "__main__":

    config_lines = [
        "set timeout 30",
        "set retries 5",
        "enable logging",
        "disable cache",
        "set log_level information"
    ]

    context = ConfigurationContext()
    expr = parse_configuration(configs=config_lines)

    for exp in expr:
        exp.interpret(context=context)

    print(context)
