from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from backend.api.dependencies import get_current_user
from backend.database import get_db
from backend.models.saved_role import SavedRole
from backend.models.user import User
from backend.schemas.workspace import (
    SavedRoleCreate,
    SavedRoleReorder,
    SavedRoleResponse,
)

router = APIRouter(prefix="/saved-roles", tags=["Saved Roles"])


@router.get("", response_model=list[SavedRoleResponse])
def list_saved_roles(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return db.scalars(
        select(SavedRole)
        .where(SavedRole.user_id == current_user.id)
        .order_by(SavedRole.sort_order.asc(), SavedRole.id.asc())
    ).all()


@router.post("", response_model=SavedRoleResponse, status_code=status.HTTP_201_CREATED)
def create_saved_role(
    payload: SavedRoleCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    max_order = db.scalar(
        select(func.coalesce(func.max(SavedRole.sort_order), -1)).where(
            SavedRole.user_id == current_user.id
        )
    )
    role = SavedRole(
        user_id=current_user.id,
        title=payload.title.strip(),
        job_description_text=payload.job_description_text,
        sort_order=(max_order or 0) + 1,
    )
    db.add(role)
    db.commit()
    db.refresh(role)
    return role


@router.put("/reorder", response_model=list[SavedRoleResponse])
def reorder_saved_roles(
    payload: SavedRoleReorder,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    roles = db.scalars(
        select(SavedRole).where(SavedRole.user_id == current_user.id)
    ).all()
    by_id = {r.id: r for r in roles}

    for idx, role_id in enumerate(payload.ordered_ids):
        if role_id in by_id:
            by_id[role_id].sort_order = idx

    db.commit()
    return db.scalars(
        select(SavedRole)
        .where(SavedRole.user_id == current_user.id)
        .order_by(SavedRole.sort_order.asc(), SavedRole.id.asc())
    ).all()


@router.delete("/{role_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_saved_role(
    role_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    role = db.scalar(
        select(SavedRole).where(SavedRole.id == role_id, SavedRole.user_id == current_user.id)
    )
    if role is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Saved role not found.")

    db.delete(role)
    db.commit()