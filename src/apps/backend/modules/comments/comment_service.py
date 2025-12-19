# here the business logic lies 

from modules.comments.comment_repository import CommentRepository

class CommentService:
    """
    service layer for comment-related business logic

    """

    def __init__(self,repository: CommentRepository):
        self.repository = repository
    
    def add_comment(self,task_id:str,content:str) -> dict:

        if not content or not content.strip():
            raise ValueError("Comment content cannot be empty.")
        
        return self.repository.add_comment(task_id=task_id,content=content)
    
    def update_comment(self,comment_id:str,content:str)->dict:
        if not content or not content.strip():
            raise ValueError("Comment content cannot be empty")
        
        updated_comment = self.repository.update_comment(comment_id,content)

        if not  updated_comment:
            raise ValueError("Comment not found")
        
        return updated_comment
    
    def delete_comment(self,comment_id:str)->None:
        deleted = self.repository.delete_comment(comment_id)

        if not deleted:
            raise ValueError("Comment not found")
    

    