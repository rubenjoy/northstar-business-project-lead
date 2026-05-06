from sqlalchemy.orm import Session
from .models import Project, ProjectAreaMap, Company

class ProjectRepository:
    def __init__(self, session: Session):
        self.session = session

    def _build_project_query(self, area=None, keyword=None):
        """Private helper to centralize join and filter logic."""
        query = self.session.query(
            Project.project_id,
            Project.project_name,
            Project.project_start,
            Project.project_end,
            Company.company_name.label('company'),
            Project.description,
            Project.project_value,
            ProjectAreaMap.area
        ).join(Company, Project.company_id == Company.company_id) \
         .join(ProjectAreaMap, Project.project_id == ProjectAreaMap.project_id)

        if area:
            query = query.filter(ProjectAreaMap.area == area)

        if keyword:
            query = query.filter(Project.project_name.ilike(f'%{keyword}%'))
            
        return query

    def get_projects(self, area=None, keyword=None, limit=10000):
        """Returns a flat list of projects up to the safety limit."""
        return self._build_project_query(area, keyword).limit(limit).all()

    def get_projects_paginated(self, area=None, keyword=None, page=1, per_page=20):
        """Returns a tuple of (items, total_count) for paginated results."""
        query = self._build_project_query(area, keyword)
        total = query.count()
        
        offset = (page - 1) * per_page
        items = query.limit(per_page).offset(offset).all()
        
        return items, total

    def get_project_by_id(self, project_id: str):
        """
        Fetch a single project by ID with relationships pre-loaded.
        """
        return self.session.query(Project).filter(Project.project_id == project_id).first()
