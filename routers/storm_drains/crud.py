"""
Storm drain CRUD operations
"""
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import Optional
from .models import StormDrain, InletType, BlockageStatus
from .schemas import StormDrainCreate, StormDrainUpdate


def get_storm_drains(
    db: Session,
    blockage_status: Optional[BlockageStatus] = None,
    inlet_type: Optional[InletType] = None,
    search: Optional[str] = None
) -> list[StormDrain]:
    query = db.query(StormDrain)
    if blockage_status:
        query = query.filter(StormDrain.blockage_status == blockage_status)
    if inlet_type:
        query = query.filter(StormDrain.inlet_type == inlet_type)
    if search:
        query = query.filter(or_(
            StormDrain.location.ilike(f"%{search}%"),
            StormDrain.drain_id.ilike(f"%{search}%")
        ))
    return query.all()


def get_storm_drain(db: Session, storm_drain_id: int) -> Optional[StormDrain]:
    return db.query(StormDrain).filter(StormDrain.id == storm_drain_id).first()


def create_storm_drain(db: Session, storm_drain_data: StormDrainCreate) -> StormDrain:
    storm_drain = StormDrain(**storm_drain_data.model_dump())
    db.add(storm_drain)
    db.commit()
    db.refresh(storm_drain)
    return storm_drain


def update_storm_drain(
    db: Session,
    storm_drain_id: int,
    storm_drain_data: StormDrainUpdate
) -> Optional[StormDrain]:
    storm_drain = get_storm_drain(db, storm_drain_id)
    if not storm_drain:
        return None
    for field, value in storm_drain_data.model_dump(exclude_unset=True).items():
        setattr(storm_drain, field, value)
    db.commit()
    db.refresh(storm_drain)
    return storm_drain


def delete_storm_drain(db: Session, storm_drain_id: int) -> bool:
    storm_drain = get_storm_drain(db, storm_drain_id)
    if not storm_drain:
        return False
    db.delete(storm_drain)
    db.commit()
    return True
