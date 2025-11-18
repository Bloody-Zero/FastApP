from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.api.dependencies import get_current_active_user
from app.crud.project import get_projects, get_project, create_project, update_project, delete_project, \
    get_projects_count
from app.schemas.project import ProjectResponse, ProjectCreate, ProjectUpdate
from app.models.user import User

router = APIRouter()


@router.get("/", response_model=List[ProjectResponse])
def read_projects(
        skip: int = 0,
        limit: int = 100,
        status: Optional[str] = Query(None),
        is_public: Optional[bool] = Query(None),
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    projects = get_projects(
        db,
        user_id=current_user.id,
        skip=skip,
        limit=limit,
        status=status,
        is_public=is_public
    )

    # Add tasks count to each project
    for project in projects:
        project.tasks_count = len(project.tasks)

    return projects


@router.get("/{project_id}", response_model=ProjectResponse)
def read_project(
        project_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    project = get_project(db, project_id=project_id)
    if project is None or project.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Project not found")

    project.tasks_count = len(project.tasks)
    return project


@router.post("/", response_model=ProjectResponse)
def create_new_project(
        project: ProjectCreate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    return create_project(db=db, project=project, user_id=current_user.id)


@router.put("/{project_id}", response_model=ProjectResponse)
def update_existing_project(
        project_id: int,
        project_update: ProjectUpdate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    project = get_project(db, project_id=project_id)
    if project is None or project.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Project not found")
    return update_project(db=db, project_id=project_id, project_update=project_update)


@router.delete("/{project_id}")
def delete_existing_project(
        project_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    project = get_project(db, project_id=project_id)
    if project is None or project.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Project not found")
    delete_project(db=db, project_id=project_id)
    return {"message": "Project deleted successfully"}