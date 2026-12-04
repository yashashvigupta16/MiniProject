from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field


class SavedRoleCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    job_description_text: str = ""


class SavedRoleReorder(BaseModel):
    ordered_ids: list[int]


class SavedRoleResponse(BaseModel):
    id: int
    title: str
    job_description_text: str
    sort_order: int
    created_at: datetime

    model_config = {"from_attributes": True}


class RoadmapToggleRequest(BaseModel):
    analysis_id: int | None = None
    task_key: str = Field(min_length=1, max_length=200)
    skill_name: str = Field(min_length=1, max_length=150)
    phase: Literal["beg", "int", "adv"]
    is_completed: bool


class RoadmapItemResponse(BaseModel):
    id: int
    analysis_id: int | None = None
    task_key: str
    skill_name: str
    phase: str
    is_completed: bool
    updated_at: datetime

    model_config = {"from_attributes": True}