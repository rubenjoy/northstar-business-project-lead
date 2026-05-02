import logging
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import Config
from .errors import register_error_handlers
from .repository import ProjectRepository # Import repository here

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Global instance, but initialized inside the factory
db = SQLAlchemy()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    engine = create_engine(app.config['SQLALCHEMY_DATABASE_URI'], **app.config['SQLALCHEMY_ENGINE_OPTIONS'])
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    # 1. Initialize Extensions
    CORS(app)
    db.init_app(app)

    def get_project_repository() -> ProjectRepository:
        """Factory function to create a ProjectRepository instance."""
        session = SessionLocal() # Get a session from the factory
        return ProjectRepository(session)

    app.project_repo_factory = get_project_repository

    # 2. Register Blueprints (Routes)
    from .routes import bp as api_bp
    app.register_blueprint(api_bp, url_prefix='/api')

    # 3. Register Global Error Handlers
    register_error_handlers(app)

    return app
