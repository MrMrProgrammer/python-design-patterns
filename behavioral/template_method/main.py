from abc import ABC, abstractmethod


class DataMiner(ABC):

    def open_file(self, path):
        return path

    def read_data(self, file):
        return "reading data"

    @abstractmethod
    def save_data_in_db(self, data):
        raise NotImplementedError

    def close_file(self, file):
        print("closing file")

    def manage_data(self, path):
        file = self.open_file(path)
        print(file)

        data = self.read_data(file)
        print(data)

        self.save_data_in_db(data)
        self.close_file(file)


class CsvDataMiner(DataMiner):
    def save_data_in_db(self, data):
        print("Saving data in CsvDataMiner")


my_data_minder = CsvDataMiner()
my_data_minder.manage_data("my csv file path")
