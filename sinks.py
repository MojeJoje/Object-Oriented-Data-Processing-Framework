from abc import ABC, abstractmethod
import csv
import pandas as pd
import logging


class DataSink(ABC):

    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

    @abstractmethod
    def write(self, data):
        pass


class CSVSink(DataSink):

    def __init__(self, filepath):
        super().__init__()
        self.filepath = filepath

    def write(self, data):

        try:

            if not data:
                return

            with open(
                self.filepath,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.DictWriter(
                    file,
                    fieldnames=data[0].keys()
                )

                writer.writeheader()
                writer.writerows(data)

            self.logger.info(
                f"Saved {len(data)} rows"
            )

        except Exception as e:
            self.logger.error(e)


class ParquetSink(DataSink):

    def __init__(self, filepath):
        super().__init__()
        self.filepath = filepath

    def write(self, data):

        try:

            df = pd.DataFrame(data)

            df.to_parquet(
                self.filepath,
                index=False
            )

            self.logger.info(
                f"Saved {len(df)} rows"
            )

        except Exception as e:
            self.logger.error(e)