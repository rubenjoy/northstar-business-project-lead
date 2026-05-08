from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import List, Optional
from .models import Ticket

def get_tickets(db: Session,
                skip: int = 0,
                limit: int = 10,
                status_filter: Optional[str] = None
            ) -> List[Ticket]:
    stmt = select(Ticket)
    if status_filter:
        stmt = stmt.where(Ticket.status == status_filter)
    stmt = stmt.offset(skip).limit(limit)
    return db.execute(stmt).scalars().all()

def get_ticket(db:Session, ticket_id: int) -> Ticket | None:
    stmt = select(Ticket).where(Ticket.id == ticket_id)
    return db.execute(stmt).scalar_one_or_none()
