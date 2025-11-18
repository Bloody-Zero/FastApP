from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.api.dependencies import get_current_active_user
from app.crud.category import get_categories, get_category, create_category, update_category, delete_category
from app.schemas.category import CategoryResponse, CategoryCreate, CategoryUpdate
from app.models.user import User

router = APIRouter()


@router.get("/", response_model=List[CategoryResponse])
def read_categories(
        skip: int = 0,
        limit: int = 100,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    categories = get_categories(db, user_id=current_user.id, skip=skip, limit=limit)

    # Add tasks count to each category
    for category in categories:
        category.tasks_count = len(category.tasks)

    return categories


@router.get("/{category_id}", response_model=CategoryResponse)
def read_category(
        category_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    category = get_category(db, category_id=category_id)
    if category is None or category.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Category not found")

    category.tasks_count = len(category.tasks)
    return category


@router.post("/", response_model=CategoryResponse)
def create_new_category(
        category: CategoryCreate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    return create_category(db=db, category=category, user_id=current_user.id)


@router.put("/{category_id}", response_model=CategoryResponse)
def update_existing_category(
        category_id: int,
        category_update: CategoryUpdate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    category = get_category(db, category_id=category_id)
    if category is None or category.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Category not found")
    return update_category(db=db, category_id=category_id, category_update=category_update)


@router.delete("/{category_id}")
def delete_existing_category(
        category_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_active_user)
):
    category = get_category(db, category_id=category_id)
    if category is None or category.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Category not found")
    delete_category(db=db, category_id=category_id)
    return {"message": "Category deleted successfully"}