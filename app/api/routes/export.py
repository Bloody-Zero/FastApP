from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional

from app.core.database import get_db
from app.api.dependencies import get_current_active_user
from app.services.advanced_export import AdvancedDataExporter, ReportGenerator
from app.models.user import User

router = APIRouter()


@router.get("/tasks")
def export_tasks(
        format: str = Query("json", regex="^(csv|json|excel)$"),
        status: Optional[str] = Query(None),
        priority: Optional[str] = Query(None),
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    """Экспорт задач пользователя"""
    filters = {}
    if status:
        filters['status'] = status
    if priority:
        filters['priority'] = priority

    try:
        exported_data = AdvancedDataExporter.export_entity_data(
            db=db,
            entity_type="tasks",
            user_id=current_user.id,
            format=format,
            filters=filters
        )

        content_type = {
            "csv": "text/csv",
            "json": "application/json",
            "excel": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        }[format]

        filename = f"tasks_export_{current_user.id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{format}"

        from fastapi.responses import Response
        return Response(
            content=exported_data,
            media_type=content_type,
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Export failed: {str(e)}")


@router.get("/reports/{report_type}")
def get_report(
        report_type: str = Query(..., regex="^(tasks_summary|projects_overview|weekly_activity)$"),
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    """Получение отчетов"""
    report = ReportGenerator.generate_user_report(db, current_user.id, report_type)
    return report