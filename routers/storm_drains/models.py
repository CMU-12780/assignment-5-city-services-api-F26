"""
Storm drain database model
"""
from sqlalchemy import Column, String, Float, Date, Enum as SQLEnum
from models.base import BaseModel
import enum


class InletType(str, enum.Enum):
    CURB = "curb"
    GRATE = "grate"
    COMBINATION = "combination"
    TRENCH = "trench"


class BlockageStatus(str, enum.Enum):
    CLEAR = "clear"
    PARTIALLY_BLOCKED = "partially_blocked"
    FULLY_BLOCKED = "fully_blocked"


class StormDrain(BaseModel):
    __tablename__ = "storm_drains"

    drain_id = Column(String, nullable=False, unique=True, index=True)
    location = Column(String, nullable=False)
    inlet_type = Column(SQLEnum(InletType), nullable=False)
    capacity_liters_per_second = Column(Float, nullable=False)
    blockage_status = Column(SQLEnum(BlockageStatus), nullable=False)
    last_inspection = Column(Date, nullable=True)
    last_cleaned = Column(Date, nullable=True)
    drainage_area_hectares = Column(Float, nullable=True)
    notes = Column(String, nullable=True)
