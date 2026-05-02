from flask import Blueprint, request, jsonify
from .schemas import ProjectQuerySchema, ProjectResponseSchema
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
    return jsonify(response_schema.dump(projects)), 200
