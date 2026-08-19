from datetime import datetime
import logging


class Pipeline:

    def __init__(
        self,
        name,
        source,
        transformers,
        sink
    ):
        self.name = name
        self.source = source
        self.transformers = transformers
        self.sink = sink

        self.logger = logging.getLogger(
            self.__class__.__name__
        )

        self.metadata = {}

    def execute(self):

        start_time = datetime.now()

        self.logger.info(
            f"Pipeline {self.name} started"
        )

        data = self.source.read()

        rows_in = len(data)

        for transformer in self.transformers:

            before = len(data)

            data = transformer.transform(data)

            after = len(data)

            self.logger.info(
                f"{transformer.__class__.__name__}: "
                f"{before} -> {after}"
            )

        rows_out = len(data)

        self.sink.write(data)

        end_time = datetime.now()

        self.metadata = {
            "pipeline_name": self.name,
            "start_time": start_time,
            "end_time": end_time,
            "rows_in": rows_in,
            "rows_out": rows_out,
            "duration_seconds":
                (end_time - start_time).total_seconds()
        }

        self.logger.info("Pipeline completed")

        return self.metadata