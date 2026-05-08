from fastapi import FastAPI, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import Optional
from .db import get_db, engine, Base
from .models import Ticket
from .schemas import TicketRead
from .service import get_tickets, get_ticket
from .route_async import router

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/tickets/", response_model=list[TicketRead])
def read_tickets(
        skip: int = Query(0, ge=0),
        limit: int = Query(10, ge=1, le=100),
        status: Optional[str] = Query(None),
        db: Session = Depends(get_db)):
    return get_tickets(db, skip, limit, status)

@app.get("/tickets/{ticket_id}", response_model=TicketRead)
def read_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = get_ticket(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ticket not found")
    return ticket

app.include_router(router, prefix="/async")
