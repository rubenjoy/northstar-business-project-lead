import logging
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from .errors import register_error_handlers
from config import Config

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

    # 1. Initialize Extensions
    # CORS is vital because your AngularJS frontend likely runs on a 
    # different port (e.g., 8000) than the Flask API (e.g., 5000)
    CORS(app)
    db.init_app(app)

    # 2. Register Blueprints (Routes)
    from .routes import bp as api_bp
    app.register_blueprint(api_bp, url_prefix='/api')

    # 3. Register Global Error Handlers
    register_error_handlers(app)

    return app