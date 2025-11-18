from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectUpdate


def get_project(db: Session, project_id: int) -> Optional[Project]:
    return db.query(Project).filter(Project.id == project_id).first()


def get_projects(
        db: Session,
        user_id: int,
        skip: int = 0,
        limit: int = 100,
        status: Optional[str] = None,
        is_public: Optional[bool] = None
) -> List[Project]:
    query = db.query(Project).filter(Project.user_id == user_id)

    if status:
        query = query.filter(Project.status == status)
    if is_public is not None:
        query = query.filter(Project.is_public == is_public)

    return query.offset(skip).limit(limit).all()


def create_project(db: Session, project: ProjectCreate, user_id: int) -> Project:
    db_project = Project(**project.dict(), user_id=user_id)
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project


def update_project(db: Session, project_id: int, project_update: ProjectUpdate) -> Optional[Project]:
    db_project = db.query(Project).filter(Project.id == project_id).first()
    if db_project:
        update_data = project_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_project, field, value)
        db.commit()
        db.refresh(db_project)
    return db_project


def delete_project(db: Session, project_id: int) -> bool:
    db_project = db.query(Project).filter(Project.id == project_id).first()
    if db_project:
        db.delete(db_project)
        db.commit()
        return True
    return False


def get_projects_count(db: Session, user_id: int) -> int:
    return db.query(Project).filter(Project.user_id == user_id).count()