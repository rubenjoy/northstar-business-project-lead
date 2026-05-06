import pytest
from unittest.mock import MagicMock

# Import Flask's test client and necessary components from the app
from app import create_app
from app.models import Company, Project, ProjectAreaMap
from app.schemas import ProjectQuerySchema, ProjectResponseSchema, ProjectDetailSchema, ProjectListResponseSchema
# No direct import of models needed here as we mock the repository

# --- Fixtures ---

@pytest.fixture(scope="session")
def app():
    """App factory for testing."""
    # We get the app instance from create_app
    # The repo_factory is not directly used here as we will mock it
    app_instance = create_app() 
    # Configure app for testing (e.g., change config, disable debug)
    app_instance.config['TESTING'] = True
    return app_instance

@pytest.fixture(scope="function")
def client(app):
    """A test client for the app."""
    return app.test_client()

@pytest.fixture(scope="function")
def mock_project_repository(app):
    """Mock the ProjectRepository and its factory."""
    mock_repo = MagicMock()
    
    # Mock the factory method to return our mock repository
    mock_repo_factory = MagicMock()
    mock_repo_factory.return_value = mock_repo
    
    # Attach the mock factory to the app context for the routes to find
    app.project_repo_factory = mock_repo_factory
    
    # Return the mock repository for asserting calls
    return mock_repo

# --- Mock Data ---
# Mock data that the repository methods will return

# For list endpoint (ProjectResponseSchema compatible)
mock_projects_list_data = [
    {
        "project_id": "p1",
        "project_name": "London Skybridge",
        "project_start": "2025-05-16 00:00:00",
        "project_end": "2026-02-28 00:00:00",
        "company": "BuildCorp",
        "description": "Phase 1 of the major London development.",
        "project_value": 500000,
        "area": "London"
    },
    {
        "project_id": "p2",
        "project_name": "Manchester Tower",
        "project_start": "2024-07-10 00:00:00",
        "project_end": "2025-04-19 00:00:00",
        "company": "Develop Ltd",
        "description": "New skyscraper in Manchester.",
        "project_value": 1200000,
        "area": "Manchester"
    }
]

# For detail endpoint (ProjectDetailSchema compatible)
def mock_project_detail_data():
    company = Company()
    company.company_name = "BuildCorp"

    project = Project()
    project.project_id = "p1"
    project.project_name = "London Skybridge"
    project.project_start = "2025-05-16 00:00:00"
    project.project_end = "2026-02-28 00:00:00"
    project.description = "Phase 1 of the major London development."
    project.project_value = 500000
    project.company = company

    area1 = ProjectAreaMap()
    area1.area = "London"
    area2 = ProjectAreaMap()
    area2.area = "South East"
    project.areas = [area1, area2]

    return project

def get_expected_response(items, total=None, page=1, per_page=20):
    """Helper to generate the expected JSON structure for list responses."""
    total_val = total if total is not None else len(items)
    pages = (total_val + per_page - 1) // per_page if per_page > 0 else 1
    return {
        "items": items,
        "metadata": {
            "total": total_val,
            "pages": pages,
            "page": page,
            "per_page": per_page,
            "has_next": page < pages,
            "has_prev": page > 1
        }
    }

# --- Test Cases for GET /api/projects ---

def test_get_projects_no_params(client, mock_project_repository):
    """Test fetching projects with no query parameters returns a flat list."""
    mock_project_repository.get_projects.return_value = mock_projects_list_data

    response = client.get('/api/projects')

    assert response.status_code == 200
    # Should be a flat list when no pagination params are provided
    assert response.get_json() == mock_projects_list_data
    mock_project_repository.get_projects.assert_called_once_with(
        area=None, keyword=None
    )

def test_get_projects_with_area_filter(client, mock_project_repository):
    """Test fetching projects filtered by area with no pagination returns a flat list."""
    filtered_data = [mock_projects_list_data[0]] 
    mock_project_repository.get_projects.return_value = filtered_data

    response = client.get('/api/projects?area=London')

    assert response.status_code == 200
    assert response.get_json() == filtered_data
    mock_project_repository.get_projects.assert_called_once_with(
        area="London", keyword=None
    )

def test_get_projects_with_keyword_filter(client, mock_project_repository):
    """Test fetching projects filtered by keyword with no pagination returns a flat list."""
    filtered_data = [mock_projects_list_data[0]]
    mock_project_repository.get_projects.return_value = filtered_data

    response = client.get('/api/projects?keyword=Skybridge')

    assert response.status_code == 200
    assert response.get_json() == filtered_data
    mock_project_repository.get_projects.assert_called_once_with(
        area=None, keyword="Skybridge"
    )

def test_get_projects_with_pagination(client, mock_project_repository):
    """Test fetching projects with pagination parameters returns metadata object."""
    paginated_data = [mock_projects_list_data[0]] 
    mock_project_repository.get_projects_paginated.return_value = (paginated_data, 25)

    response = client.get('/api/projects?page=2&per_page=10')

    assert response.status_code == 200
    # Should be the metadata object when pagination params are provided
    assert response.get_json() == get_expected_response(paginated_data, total=25, page=2, per_page=10)
    mock_project_repository.get_projects_paginated.assert_called_once_with(
        area=None, keyword=None, page=2, per_page=10
    )

def test_get_projects_return_all_no_pagination(client, mock_project_repository):
    """Test that if no pagination params are given, all projects are returned as a flat list."""
    mock_project_repository.get_projects.return_value = mock_projects_list_data

    response = client.get('/api/projects')

    assert response.status_code == 200
    assert response.get_json() == mock_projects_list_data
    mock_project_repository.get_projects.assert_called_once_with(
        area=None, keyword=None
    )

def test_get_projects_empty_results(client, mock_project_repository):
    """Test when filters yield no projects with no pagination returns an empty flat list."""
    mock_project_repository.get_projects.return_value = []

    response = client.get('/api/projects?area=NonExistentArea')

    assert response.status_code == 200
    assert response.get_json() == []
    mock_project_repository.get_projects.assert_called_once_with(
        area="NonExistentArea", keyword=None
    )

def test_get_projects_partial_pagination_triggers_metadata(client, mock_project_repository):
    """Test that providing only 'per_page' triggers the paginated metadata view."""
    paginated_data = mock_projects_list_data
    mock_project_repository.get_projects_paginated.return_value = (paginated_data, 2)

    response = client.get('/api/projects?per_page=5')

    assert response.status_code == 200
    # Default page=1 should be used
    assert response.get_json() == get_expected_response(paginated_data, total=2, page=1, per_page=5)
    mock_project_repository.get_projects_paginated.assert_called_once_with(
        area=None, keyword=None, page=1, per_page=5
    )

def test_get_projects_invalid_pagination_page(client, mock_project_repository):
    """Test invalid 'page' parameter returns 400."""
    response = client.get('/api/projects?page=abc')
    assert response.status_code == 400
    assert "Invalid parameters" in response.get_json()["error"]
    assert "page" in response.get_json()["messages"]
    mock_project_repository.get_projects.assert_not_called() # Ensure repository method isn't called

    response_zero_page = client.get('/api/projects?page=0')
    assert response_zero_page.status_code == 400
    assert "Invalid parameters" in response_zero_page.get_json()["error"]
    assert "page" in response_zero_page.get_json()["messages"]
    mock_project_repository.get_projects.assert_not_called()

def test_get_projects_invalid_pagination_per_page(client, mock_project_repository):
    """Test invalid 'per_page' parameter returns 400."""
    response = client.get('/api/projects?per_page=xyz')
    assert response.status_code == 400
    assert "Invalid parameters" in response.get_json()["error"]
    assert "per_page" in response.get_json()["messages"]
    mock_project_repository.get_projects.assert_not_called()

    response_zero_per_page = client.get('/api/projects?per_page=0')
    assert response_zero_per_page.status_code == 400
    assert "Invalid parameters" in response_zero_per_page.get_json()["error"]
    assert "per_page" in response_zero_per_page.get_json()["messages"]
    mock_project_repository.get_projects.assert_not_called()

# --- Test Cases for GET /api/projects/{id} ---

def test_get_project_detail_by_id_success(client, mock_project_repository):
    """Test fetching a single project by ID successfully."""
    mock_data = mock_project_detail_data()
    mock_project_repository.get_project_by_id.return_value = mock_data
    expected = ProjectDetailSchema().dump(mock_data)

    response = client.get('/api/projects/p1')

    assert response.status_code == 200
    assert response.get_json() == expected
    mock_project_repository.get_project_by_id.assert_called_once_with("p1")

def test_get_project_detail_by_id_not_found(client, mock_project_repository):
    """Test fetching a project by ID when it does not exist."""
    mock_project_repository.get_project_by_id.return_value = None # Simulate not found

    response = client.get('/api/projects/non-existent-id')

    assert response.status_code == 404
    assert response.get_json()["error"] == "Project Not Found"
    mock_project_repository.get_project_by_id.assert_called_once_with("non-existent-id")
