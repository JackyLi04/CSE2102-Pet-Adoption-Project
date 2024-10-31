from flask import Flask, jsonify
from pets import pets_blueprint
from visits import visits_blueprint

app = Flask(__name__)
app.register_blueprint(pets_blueprint, url_prefix='/api/pets')
app.register_blueprint(visits_blueprint, url_prefix='/api/visits')

# Root endpoint
@app.route("/")
def index():
    return jsonify({"message": "Welcome to the API!"}), 200
