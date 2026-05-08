from sqlalchemy.orm import Session
from app.db import engine, Base
from app.models import Ticket

Base.metadata.create_all(bind=engine)

def insert_ticket(title: str, status: str = "open") -> Ticket:
    """Insert a single ticket and return it with DB-generated fields."""
    with Session(engine) as session:
        new_ticket = Ticket(title=title, status=status)
        session.add(new_ticket)
        session.commit()
        session.refresh(new_ticket)
        return new_ticket

if __name__ == "__main__":
    samples = [
        ("Fix login bug", "open"),
        ("Update README", "In Progress"),
        ("Deploy v1.0", "closed"),
    ]
    for title, status in samples:
        t = insert_ticket(title, status)
        print(f"Created: ID={t.id} | {t.title} | {t.status}")
