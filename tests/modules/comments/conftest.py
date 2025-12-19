#this file sets up common test utilities -> flask app,test client, shared set up fro comment tests
import sys
import os

import pytest
from flask import Flask


# Add backend source root to PYTHONPATH
sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../../../src/apps/backend")
    ),
)


from modules.comments.comment_repository import CommentRepository
from modules.comments.comment_service import CommentService
from modules.comments.rest_api.comment_view import CommentView
from modules.comments.rest_api.comment_router import create_comment_router  


@pytest.fixture

def app():
    """  
    creates a flask app instance for comment tests.
    """
    app = Flask(__name__)
    app.register_blueprint(create_comment_router())
    return app

@pytest.fixture
def client(app):
    """
    creates a test client for API tests
    """
    return app.test_client()

@pytest.fixture
def comment_service():
    """
    creates a comment service instance for service -level tests
    """
    repository = CommentRepository()
    service = CommentService(repository)
    return service
