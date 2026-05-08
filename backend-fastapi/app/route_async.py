from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from .db_async import get_async_db
from .schemas import TicketRead
from .service_async import get_tickets_async

router = APIRouter()

@router.get("/", response_model=list[TicketRead])
async def read_tickets_async(
        skip: int = Query(0, ge=0),
        limit: int = Query(10, ge=1, le=100),
        status: Optional[str] = Query(None),
        db: AsyncSession = Depends(get_async_db)
    ):
    return await get_tickets_async(db, skip, limit, status)
