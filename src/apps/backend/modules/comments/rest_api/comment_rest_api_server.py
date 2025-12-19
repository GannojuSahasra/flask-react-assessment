from flask import Blueprint
from modules.comments.rest_api.comment_router import create_comment_router

class CommentRestApiServer:
    """
    registers comment-related REST APIs
    """
    @staticmethod
    def create()->Blueprint:
        """  
        creates and returns a blueprint for comment REST APIs
        """
        comment_router = create_comment_router()
        return comment_router
    

