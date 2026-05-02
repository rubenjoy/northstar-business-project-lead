from flask import jsonify
from marshmallow import ValidationError

def register_error_handlers(app):
    
    @app.errorhandler(ValidationError)
    def handle_validation_error(e):
        return jsonify({"error": "Validation Error", "messages": e.messages}), 400

    @app.errorhandler(404)
    def handle_not_found(e):
        return jsonify({"error": "Not Found", "message": "The requested resource was not found"}), 404

    @app.errorhandler(500)
    def handle_internal_server_error(e):
        return jsonify({"error": "Internal Server Error", "message": "An unexpected error occurred"}), 500

    @app.errorhandler(Exception)
    def handle_unexpected_exception(e):
        # In a real app, we would log the stack trace here
        return jsonify({"error": "Unexpected Error", "message": str(e)}), 500
