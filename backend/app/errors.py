import logging
from flask import jsonify
from marshmallow import ValidationError
from sqlalchemy.exc import SQLAlchemyError

logger = logging.getLogger(__name__)

def register_error_handlers(app):
    
    @app.errorhandler(ValidationError)
    def handle_validation_error(e):
        """Handle Marshmallow validation errors (400)."""
        return jsonify({
            "error": "Validation Error",
            "messages": e.messages
        }), 400

    @app.errorhandler(SQLAlchemyError)
    def handle_db_error(e):
        """Handle database-related errors (500)."""
        # Log the full error for internal debugging
        logger.error(f"Database error occurred: {str(e)}", exc_info=True)
        # Return a sanitized message to the client
        return jsonify({
            "error": "Database Access Error",
            "message": "An error occurred while communicating with the database."
        }), 500

    @app.errorhandler(404)
    def handle_not_found(e):
        """Handle 404 Not Found errors."""
        return jsonify({
            "error": "Not Found",
            "message": "The requested resource was not found."
        }), 404

    @app.errorhandler(Exception)
    def handle_unexpected_exception(e):
        """Catch-all for any other unhandled exceptions (500)."""
        # Log the traceback for debugging
        logger.error(f"Unexpected error: {str(e)}", exc_info=True)
        return jsonify({
            "error": "Internal Server Error",
            "message": "An unexpected error occurred on the server."
        }), 500
