import uuid
from typing import Dict,List

class CommentRepository:
    """
    Repository layer for comments
    uses in-memory storage for simplicity
    """
    def __init__(self):
        #key : comment_id, value: comment_data
        self._comments: Dict[str,Dict] = {}
    
    # CRUD OPERATIONS

    # this repository is only for data access , all the business logic is written in service layer
    
    # PUT  OPERATION -> adds in the stored data
    def add_comment(self,task_id:str,content:str) -> Dict:
        comment_id = str(uuid.uuid4())
        comment = {
            "id": comment_id,
            "task_id": task_id,
            "content": content
        }
        self._comments[comment_id] = comment
        return comment

    #UPDATE OPERATION -> where it updates the stored data
    def update_comment(self,comment_id:str,content:str) -> Dict | None:
        if comment_id not in self._comments:
            return None

        self._comments[comment_id]["content"] = content
        return self._comments[comment_id]

    # DELETE OPERATION -> where it deletes from the stored data
    def delete_comment(self,comment_id:str) -> bool:
        if comment_id not in self._comments:
            return False
        del self._comments[comment_id]
        return True
    
    # GET OPERATION -> gives all the data related to a task stored there
    def get_comments_by_task(self,task_id:str) -> List[Dict]:
        return [
            comment 
            for comment in self._comments.values()
            if comment["task_id"] == task_id
        ]

