"""
Storm drain Pydantic schemas for request/response validation
"""
from pydantic import BaseModel, ConfigDict, Field
from datetime import date, datetime
from typing import Optional
from .models import InletType, BlockageStatus


class StormDrainBase(BaseModel):
    drain_id: str = Field(..., min_length=1)
    location: str = Field(..., min_length=1)
    inlet_type: InletType
    capacity_liters_per_second: float = Field(..., gt=0)
    blockage_status: BlockageStatus
    last_inspection: Optional[date] = None
    last_cleaned: Optional[date] = None
    drainage_area_hectares: Optional[float] = Field(None, gt=0)
    notes: Optional[str] = None


class StormDrainCreate(StormDrainBase):
    pass


class StormDrainUpdate(BaseModel):
    drain_id: Optional[str] = Field(None, min_length=1)
    location: Optional[str] = Field(None, min_length=1)
    inlet_type: Optional[InletType] = None
    capacity_liters_per_second: Optional[float] = Field(None, gt=0)
    blockage_status: Optional[BlockageStatus] = None
    last_inspection: Optional[date] = None
    last_cleaned: Optional[date] = None
    drainage_area_hectares: Optional[float] = Field(None, gt=0)
    notes: Optional[str] = None


class StormDrainResponse(StormDrainBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class StormDrainListResponse(BaseModel):
    total: int
    storm_drains: list[StormDrainResponse]
