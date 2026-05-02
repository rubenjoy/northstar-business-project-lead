from app import create_app

# Create the app instance and get the repository factory
app = create_app()

if __name__ == "__main__":
    # We use 0.0.0.0 to make it accessible in containerized environments
    # as discussed for the production "zoom out" strategy
    app.run(host='0.0.0.0', port=5000, debug=True)
