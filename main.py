"""Main application file for registering blueprints and setting up routes."""

from flask import Flask, jsonify
from pets import pets_blueprint
from visits import visits_blueprint

app = Flask(__name__)

# Register blueprints for modular endpoints
app.register_blueprint(pets_blueprint, url_prefix='/api/pets')
app.register_blueprint(visits_blueprint, url_prefix='/api/visits')

@app.route("/")
def index():
    """Root endpoint that returns a welcome message."""
    return jsonify({"message": "Welcome to the API!"}), 200
