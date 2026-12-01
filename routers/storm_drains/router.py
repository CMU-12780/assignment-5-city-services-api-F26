"""
Storm Drain Router
FastAPI endpoints for storm drain management
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional

from database import get_db
from .models import InletType, BlockageStatus
from .schemas import StormDrainCreate, StormDrainUpdate, StormDrainResponse, StormDrainListResponse
from . import crud

router = APIRouter()


@router.get("/", response_model=StormDrainListResponse)
def list_storm_drains(
    blockage_status: Optional[BlockageStatus] = None,
    inlet_type: Optional[InletType] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db)
) -> StormDrainListResponse:
    """
    List all storm drains with optional filtering
    - **blockage_status**: Filter by blockage status (clear, partially_blocked, fully_blocked)
    - **inlet_type**: Filter by inlet type (curb, grate, combination, trench)
    - **search**: Search term for location or drain_id (case-insensitive)
    """
    storm_drains = crud.get_storm_drains(db, blockage_status, inlet_type, search)
    return StormDrainListResponse(total=len(storm_drains), storm_drains=storm_drains)


@router.post("/", response_model=StormDrainResponse, status_code=status.HTTP_201_CREATED)
def create_storm_drain(storm_drain: StormDrainCreate, db: Session = Depends(get_db)) -> StormDrainResponse:
    """
    Create a new storm drain
    Provide all required storm drain information including:
    - Drain ID and location
    - Inlet type and flow capacity
    - Current blockage status
    """
    return crud.create_storm_drain(db, storm_drain)


@router.get("/{storm_drain_id}", response_model=StormDrainResponse)
def get_storm_drain(storm_drain_id: int, db: Session = Depends(get_db)) -> StormDrainResponse:
    """
    Get a specific storm drain by ID
    Returns detailed information about a single storm drain.
    """
    storm_drain = crud.get_storm_drain(db, storm_drain_id)
    if not storm_drain:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Storm drain not found")
    return storm_drain


@router.put("/{storm_drain_id}", response_model=StormDrainResponse)
def update_storm_drain(
    storm_drain_id: int,
    storm_drain: StormDrainUpdate,
    db: Session = Depends(get_db)
) -> StormDrainResponse:
    """
    Update an existing storm drain
    All fields are optional - only provided fields will be updated.
    Use this to update inspection dates, blockage status, or any other storm drain information.
    """
    updated = crud.update_storm_drain(db, storm_drain_id, storm_drain)
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Storm drain not found")
    return updated


@router.delete("/{storm_drain_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_storm_drain(storm_drain_id: int, db: Session = Depends(get_db)) -> None:
    """
    Delete a storm drain
    Permanently removes a storm drain from the system.
    Returns 204 No Content on success.
    """
    if not crud.delete_storm_drain(db, storm_drain_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Storm drain not found")
