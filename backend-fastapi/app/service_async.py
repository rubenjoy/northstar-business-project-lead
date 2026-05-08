from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List, Optional
from .models import Ticket

async def get_tickets_async(
        db: AsyncSession,
        skip: int = 0,
        limit: int = 0,
        status_filter: Optional[str] = None
    ) -> List[Ticket]:
    stmt = select(Ticket)
    if status_filter:
        stmt = stmt.where(Ticket.status == status_filter)
    stmt = stmt.offset(skip).limit(limit).order_by(Ticket.created_at.desc())

    result = await db.execute(stmt)
    return result.scalars().all()
