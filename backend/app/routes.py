from flask import Blueprint, request, jsonify
from .schemas import ProjectQuerySchema, ProjectResponseSchema, ProjectDetailSchema
from .repository import ProjectRepository
from . import db
from marshmallow import ValidationError

bp = Blueprint('api', __name__)

@bp.route('/projects', methods=['GET'])
def get_projects():
    # 1. Validate Input
    query_schema = ProjectQuerySchema()
    try:
        params = query_schema.load(request.args)
    except ValidationError as err:
        return jsonify({"error": "Invalid parameters", "messages": err.messages}), 400

    # 2. Fetch Data via Repository
    # Use the session from your SQLAlchemy setup
    repo = ProjectRepository(db.session)
    projects = repo.get_projects(
        area=params.get('area'),
        keyword=params.get('keyword'),
        page=params.get('page'),
        per_page=params.get('per_page')
    )

    # 3. Serialize Output to Raw Array
    response_schema = ProjectResponseSchema(many=True)
    data = response_schema.dump(projects)
    
    return jsonify(data), 200

@bp.route('/projects/<project_id>', methods=['GET'])
def get_project_detail(project_id):
    """
    Endpoint to get detailed information about a single project.
    """
    repo = ProjectRepository(db.session)
    project = repo.get_project_by_id(project_id)

    if not project:
        return jsonify({"error": "Project Not Found", "message": f"No project found with ID {project_id}"}), 404

    schema = ProjectDetailSchema()
    return jsonify(schema.dump(project)), 200
