import pandas as pd
from fastapi import HTTPException
from sqlalchemy.orm import Session
from typing import List
import json
import csv
import io


class DataExporter:
    @staticmethod
    def to_csv(data: List[dict]) -> str:
        if not data:
            return ""

        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
        return output.getvalue()

    @staticmethod
    def to_json(data: List[dict]) -> str:
        return json.dumps(data, indent=2, default=str)

    @staticmethod
    def export_tasks(tasks: List[dict], format: str) -> str:
        if format == "csv":
            return DataExporter.to_csv(tasks)
        elif format == "json":
            return DataExporter.to_json(tasks)
        else:
            raise HTTPException(status_code=400, detail="Unsupported format")