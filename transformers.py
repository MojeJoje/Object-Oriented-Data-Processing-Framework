from abc import ABC, abstractmethod
import logging
from statistics import mean


class DataTransformer(ABC):

    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

    @abstractmethod
    def transform(self, data):
        pass


class DuplicateRemover(DataTransformer):

    def transform(self, data): # type: ignore
        try:
            seen = set()
            result = []

            for row in data:
                key = tuple(sorted(row.items()))

                if key not in seen:
                    seen.add(key)
                    result.append(row)

            self.logger.info(
                f"Removed {len(data) - len(result)} duplicates"
            )

            return result

        except Exception as e:
            self.logger.error(e)
            return data


class NullHandler(DataTransformer):

    def __init__(self, strategy):
        super().__init__()
        self.strategy = strategy

    def transform(self, data): # pyright: ignore[reportIncompatibleMethodOverride]

        try:

            for column, rule in self.strategy.items():

                if rule == "drop":

                    data = [
                        row
                        for row in data
                        if row.get(column) not in ("", None, "None")
                    ]

                elif rule == "mean":

                    values = []

                    for row in data:
                        try:
                            values.append(float(row[column]))
                        except:
                            pass

                    avg = mean(values)

                    for row in data:
                        if row.get(column) in ("", None, "None"):
                            row[column] = avg

                else:

                    for row in data:
                        if row.get(column) in ("", None, "None"):
                            row[column] = rule

            return data

        except Exception as e:
            self.logger.error(e)
            return data


class TypeCaster(DataTransformer):

    def __init__(self, column_types):
        super().__init__()
        self.column_types = column_types

    def transform(self, data):

        try:

            for row in data:

                for col, dtype in self.column_types.items():

                    try:

                        if dtype == "float":
                            row[col] = float(row[col])

                        elif dtype == "int":
                            row[col] = int(float(row[col]))

                        elif dtype == "str":
                            row[col] = str(row[col])

                    except:
                        pass

            return data

        except Exception as e:
            self.logger.error(e)
            return data


class ColumnFilter(DataTransformer):

    def __init__(self, columns):
        super().__init__()
        self.columns = columns

    def transform(self, data): # type: ignore

        try:
            return [
                {
                    key: value
                    for key, value in row.items()
                    if key in self.columns
                }
                for row in data
            ]

        except Exception as e:
            self.logger.error(e)
            return data