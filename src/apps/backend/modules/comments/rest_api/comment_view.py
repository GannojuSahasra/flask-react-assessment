# this is where we connect with flask

#flask request --> service --> response
#this will receive the request -> calls the commentservice --> retuns json response

from flask import jsonify,request
from modules.comments.comment_service import CommentService

class CommentView:

    def __init__(self,comment_service: CommentService):
        self.comment_service = comment_service
    
    def add_comment(self,task_id:str):
        try:
            data = request.get_json()    #gets the json body from client/frontend
            content = data.get("content")

            comment = self.comment_service.add_comment(task_id,content)

            return jsonify(comment),201  
        
        except ValueError as exc:
            #jsonify converts python dict to json response
            return jsonify({"error":str(exc)}),400    
    
    def update_comment(self,comment_id:str):
        try:
            data = request.get_json()
            content = data.get("content")

            comment = self.comment_service.update_comment(comment_id,content)

            return jsonify(comment),200
        
        except ValueError as exc:
            return jsonify({"error": str(exc)}),400
    
    def delete_comment(self,comment_id:str):
        try:
            self.comment_service.delete_comment(comment_id)
            return jsonify({"message":"Comment deleted successfully"}),200
        
        except ValueError as exc:
            return jsonify({"error":str(exc)}),404