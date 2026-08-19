from abc import ABC, abstractmethod
import csv
import json
import logging


class DataSource(ABC):

    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

    @abstractmethod
    def read(self):
        pass


class CSVSource(DataSource):

    def __init__(self, filepath):
        super().__init__()
        self.filepath = filepath

    def read(self): # type: ignore
        try:
            with open(self.filepath, "r", encoding="utf-8") as file:
                data = list(csv.DictReader(file))

            self.logger.info(f"Loaded {len(data)} rows")
            return data

        except Exception as e:
            self.logger.error(f"Error reading CSV: {e}")
            return []


class JSONSource(DataSource):

    def __init__(self, filepath):
        super().__init__()
        self.filepath = filepath

    def read(self): # type: ignore
        try:
            with open(self.filepath, "r", encoding="utf-8") as file:
                data = json.load(file)

            self.logger.info(f"Loaded {len(data)} rows")
            return data

        except Exception as e:
            self.logger.error(f"Error reading JSON: {e}")
            return []