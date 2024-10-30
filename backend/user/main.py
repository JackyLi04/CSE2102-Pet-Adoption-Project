from flask import Flask # type: ignore
from user import user_routes  # Import user-related routes
from adoption import adoption_routes  # Import adoption-related routes

app = Flask(__name__)

# Register the blueprints (routes)
app.register_blueprint(user_routes)       # Registers all user-related routes
app.register_blueprint(adoption_routes)   # Registers all adoption-related routes

if __name__ == '__main__':
    app.run(debug=True)
