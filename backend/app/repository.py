from sqlalchemy.orm import Session
from .models import Project, ProjectAreaMap, Company

class ProjectRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_projects(self, area=None, keyword=None, page=None, per_page=None):
        # Base query joining projects with companies and area map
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

        # Get total count before applying limit/offset
        total = query.count()

        # Apply default pagination if missing
        p_page = page if page is not None else 1
        p_per_page = per_page if per_page is not None else 20
        
        offset = (p_page - 1) * p_per_page
        items = query.limit(p_per_page).offset(offset).all()
        
        return items, total

    def get_project_by_id(self, project_id: str):
        """
        Fetch a single project by ID with relationships pre-loaded.
        """
        return self.session.query(Project).filter(Project.project_id == project_id).first()
