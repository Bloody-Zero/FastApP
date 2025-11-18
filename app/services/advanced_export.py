import pandas as pd
from fastapi import HTTPException
from sqlalchemy.orm import Session
from typing import List, Dict, Any
import json
import csv
import io
from datetime import datetime


class AdvancedDataExporter:
    @staticmethod
    def export_entity_data(
            db: Session,
            entity_type: str,
            user_id: int,
            format: str,
            filters: Dict[str, Any] = None
    ) -> str:
        """Экспорт данных сущности с поддержкой фильтров"""

        data = AdvancedDataExporter._get_entity_data(db, entity_type, user_id, filters)

        if format == "csv":
            return AdvancedDataExporter._to_csv(data)
        elif format == "json":
            return AdvancedDataExporter._to_json(data)
        elif format == "excel":
            return AdvancedDataExporter._to_excel(data, entity_type)
        else:
            raise HTTPException(status_code=400, detail="Unsupported format")

    @staticmethod
    def _get_entity_data(db: Session, entity_type: str, user_id: int, filters: Dict[str, Any] = None):
        """Получение данных сущности с применением фильтров"""
        # Здесь должна быть логика получения данных из БД
        # В реальном приложении это будет обращение к соответствующим CRUD функциям
        pass

    @staticmethod
    def _to_csv(data: List[Dict]) -> str:
        if not data:
            return ""

        output = io.StringIO()
        if data:
            writer = csv.DictWriter(output, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        return output.getvalue()

    @staticmethod
    def _to_json(data: List[Dict]) -> str:
        return json.dumps(data, indent=2, default=str, ensure_ascii=False)

    @staticmethod
    def _to_excel(data: List[Dict], entity_type: str) -> bytes:
        if not data:
            return b""

        df = pd.DataFrame(data)
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name=entity_type, index=False)
        return output.getvalue()


class ReportGenerator:
    @staticmethod
    def generate_user_report(db: Session, user_id: int, report_type: str) -> Dict[str, Any]:
        """Генерация отчетов для пользователя"""

        reports = {
            "tasks_summary": ReportGenerator._generate_tasks_summary(db, user_id),
            "projects_overview": ReportGenerator._generate_projects_overview(db, user_id),
            "weekly_activity": ReportGenerator._generate_weekly_activity(db, user_id)
        }

        return reports.get(report_type, {})

    @staticmethod
    def _generate_tasks_summary(db: Session, user_id: int) -> Dict[str, Any]:
        """Сводка по задачам"""
        from app.crud.task import get_tasks

        tasks = get_tasks(db, user_id, limit=1000)

        status_count = {}
        priority_count = {}

        for task in tasks:
            status_count[task.status] = status_count.get(task.status, 0) + 1
            priority_count[task.priority] = priority_count.get(task.priority, 0) + 1

        return {
            "total_tasks": len(tasks),
            "status_distribution": status_count,
            "priority_distribution": priority_count,
            "completed_tasks": status_count.get('completed', 0),
            "pending_tasks": status_count.get('pending', 0)
        }