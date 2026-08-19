import logging

from sources import CSVSource
from transformers import (
    DuplicateRemover,
    NullHandler,
    TypeCaster,
    ColumnFilter
)
from sinks import ParquetSink
from pipeline import Pipeline


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)


pipeline_config = {
    "name": "daily_data_clean",

    "source": {
        "type": "CSV",
        "path": "data/input.csv"
    },

    "transformers": [

        {
            "type": "DuplicateRemover"
        },

        {
            "type": "NullHandler",
            "strategy": {
                "region": "Unknown",
                "product": "Unknown",
                "sales_amount": "mean"
            }
        },

        {
            "type": "TypeCaster",
            "column_types": {
                "sales_amount": "float",
                "quantity": "int"
            }
        },

        {
            "type": "ColumnFilter",
            "columns": [
                "record_id",
                "order_date",
                "region",
                "product",
                "channel",
                "sales_amount",
                "quantity"
            ]
        }
    ],

    "sink": {
        "type": "Parquet",
        "path": "output/output_final.parquet"
    }
}


source = CSVSource(
    pipeline_config["source"]["path"]
)

transformers = [

    DuplicateRemover(),

    NullHandler(
        pipeline_config["transformers"][1]["strategy"]
    ),

    TypeCaster(
        pipeline_config["transformers"][2]["column_types"]
    ),

    ColumnFilter(
        pipeline_config["transformers"][3]["columns"]
    )
]

sink = ParquetSink(
    pipeline_config["sink"]["path"]
)

pipeline = Pipeline(
    name=pipeline_config["name"],
    source=source,
    transformers=transformers,
    sink=sink
)

metadata = pipeline.execute()

print("\nPipeline Metadata")
print("-" * 50)

for key, value in metadata.items():
    print(f"{key}: {value}")