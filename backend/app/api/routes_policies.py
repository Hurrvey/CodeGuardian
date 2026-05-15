"""Policies API routes"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.core.database import get_db
from app.models.policy import Policy
from app.schemas.policy import PolicyCreate, PolicyUpdate, PolicyResponse

router = APIRouter()


@router.get("/policies", response_model=List[PolicyResponse])
async def list_policies(db: AsyncSession = Depends(get_db)):
    """List all policies."""
    result = await db.execute(select(Policy).order_by(Policy.created_at.desc()))
    policies = result.scalars().all()
    return policies


@router.post("/policies", response_model=PolicyResponse)
async def create_policy(policy_data: PolicyCreate, db: AsyncSession = Depends(get_db)):
    """Create a new policy."""
    policy = Policy(**policy_data.model_dump())
    db.add(policy)
    await db.flush()
    await db.refresh(policy)
    return policy


@router.put("/policies/{policy_id}", response_model=PolicyResponse)
async def update_policy(policy_id: int, policy_data: PolicyUpdate, db: AsyncSession = Depends(get_db)):
    """Update an existing policy."""
    policy = await db.get(Policy, policy_id)
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")

    update_data = policy_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(policy, key, value)

    await db.flush()
    await db.refresh(policy)
    return policy


@router.delete("/policies/{policy_id}")
async def delete_policy(policy_id: int, db: AsyncSession = Depends(get_db)):
    """Delete a policy."""
    policy = await db.get(Policy, policy_id)
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")

    await db.delete(policy)
    return {"message": "Policy deleted"}
