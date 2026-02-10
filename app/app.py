# Initialize Flask app, load config, register blueprints
from flask import Flask

from .routes import register_routes  # Routes register


# Initialize the flask app
def create_app():
    app = Flask(__name__)

    register_routes(app)
    return app
