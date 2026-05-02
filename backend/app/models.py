from sqlalchemy import String, Integer, ForeignKey, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from typing import List, Optional

class Base(DeclarativeBase):
    pass

class Company(Base):
    __tablename__ = "companies"

    company_id: Mapped[str] = mapped_column(String, primary_key=True)
    company_name: Mapped[str] = mapped_column(String, nullable=False)

    # Relationships
    projects: Mapped[List["Project"]] = relationship(back_populates="company")

class Project(Base):
    __tablename__ = "projects"

    project_id: Mapped[str] = mapped_column(String, primary_key=True)
    project_name: Mapped[str] = mapped_column(String, nullable=False)
    project_start: Mapped[str] = mapped_column(String, nullable=False)
    project_end: Mapped[str] = mapped_column(String, nullable=False)
    company_id: Mapped[str] = mapped_column(String, ForeignKey("companies.company_id"), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text)
    project_value: Mapped[int] = mapped_column(Integer, nullable=False)

    # Relationships
    company: Mapped["Company"] = relationship(back_populates="projects")
    areas: Mapped[List["ProjectAreaMap"]] = relationship(back_populates="project")

class ProjectAreaMap(Base):
    __tablename__ = "project_area_map"

    project_id: Mapped[str] = mapped_column(String, ForeignKey("projects.project_id"), primary_key=True)
    area: Mapped[str] = mapped_column(String, primary_key=True)

    # Relationships
    project: Mapped["Project"] = relationship(back_populates="areas")
