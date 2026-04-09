from abc import ABC, abstractmethod
from enum import Enum


class LogLevel(Enum):
    INFO = 1
    DEBUG = 2
    WARNING = 3
    ERROR = 4
    CRITICAL = 5


class Logger(ABC):
    def __init__(self, level: LogLevel) -> None:
        self._log_level = level
        self._next_logger = None

    def set_next(self, logger: "Logger") -> "Logger":
        self._next_logger = logger
        return logger

    def log_message(self, level: LogLevel, message: str):
        if self._log_level.value <= level.value:
            self.write(message)

        if self._next_logger is not None:
            self._next_logger.log_message(level, message)

    @abstractmethod
    def write(self, message: str):
        pass


class ConsoleLogger(Logger):
    def write(self, message: str):
        print(f"Console logger: {message}")


class FileLogger(Logger):
    def write(self, message: str):
        print(f"File logger: {message}")


class EmailLogger(Logger):
    def write(self, message: str):
        print(f"Email logger: {message}")


def setup_chain() -> Logger:
    console_logger = ConsoleLogger(LogLevel.INFO)
    file_logger = FileLogger(LogLevel.ERROR)
    email_logger = EmailLogger(LogLevel.CRITICAL)

    console_logger.set_next(file_logger).set_next(email_logger)

    return console_logger


if __name__ == "__main__":
    logger_chain = setup_chain()

    logger_chain.log_message(LogLevel.CRITICAL, "Information message")
