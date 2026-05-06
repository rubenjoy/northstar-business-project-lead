from flask import Blueprint, request, jsonify, current_app
from .schemas import ProjectQuerySchema, ProjectDetailSchema, ProjectListResponseSchema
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

    # 2. Fetch Data using Repository Factory
    project_repo_factory = current_app.project_repo_factory
    repo = project_repo_factory() # Call factory to get repository

    page = params.get('page', 1)
    per_page = params.get('per_page', 20)

    items, total = repo.get_projects(
        area=params.get('area'),
        keyword=params.get('keyword'),
        page=page,
        per_page=per_page
    )

    # 3. Calculate Metadata
    pages = (total + per_page - 1) // per_page if per_page > 0 else 1
    metadata = {
        "total": total,
        "pages": pages,
        "page": page,
        "per_page": per_page,
        "has_next": page < pages,
        "has_prev": page > 1
    }

    # 4. Serialize Output
    response_schema = ProjectListResponseSchema()
    data = response_schema.dump({
        "items": items,
        "metadata": metadata
    })
    
    if not data["items"]:
        current_app.logger.info(f"Search hit zero results for params: {params}")

    return jsonify(data), 200

@bp.route('/projects/<project_id>', methods=['GET'])
def get_project_detail(project_id):
    """
    Endpoint to get detailed information about a single project.
    """
    project_repo_factory = current_app.project_repo_factory
    repo = project_repo_factory()

    project = repo.get_project_by_id(project_id)

    if not project:
        return jsonify({"error": "Project Not Found", "message": f"No project found with ID {project_id}"}), 404

    schema = ProjectDetailSchema()
    return jsonify(schema.dump(project)), 200
