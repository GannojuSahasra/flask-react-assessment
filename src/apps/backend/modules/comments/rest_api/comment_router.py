# this file will deifine routes.
#connects them to commentview methods

from flask import Blueprint
from modules.comments.comment_repository import CommentRepository
from modules.comments.comment_service import CommentService
from modules.comments.rest_api.comment_view import CommentView


def create_comment_router():
    """
    creates annd returns a blueprint for comment-related routes
    """
    comment_blueprint = Blueprint("comments",__name__)

    #dependecy wiring
    repository = CommentRepository()
    service = CommentService(repository)
    view = CommentView(service)

    #routes
    comment_blueprint.add_url_rule(
        "/tasks/<task_id>/comments",
        view_func = view.add_comment,
        methods = ["POST"],
    )

    comment_blueprint.add_url_rule(
        "/comments/<comment_id>",
        view_func = view.update_comment,
        methods = ["PUT"],
    )

    comment_blueprint.add_url_rule(
        "/comments/<comment_id>",
        view_func = view.delete_comment,
        methods = ["DELETE"],    
    )

    return comment_blueprint