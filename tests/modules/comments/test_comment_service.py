#service level tests 

import pytest

def test_add_comment_success(comment_service):
    task_id = "task-123"
    content = "This is a test comment."

    comment = comment_service.add_comment(task_id, content)

    assert comment["task_id"] == task_id
    assert comment["content"] == content
    assert "id" in comment


def test_add_comment_empty_content_raises_value_error(comment_service):
    task_id = "task1"
    # content = "   "  # empty content

    with pytest.raises(ValueError) as exc:
        comment_service.add_comment(task_id, "")
    
    assert str(exc.value) == "Comment content cannot be empty."

def test_update_comment_success(comment_service):
    task_id = "task-123"
    content = "original comment."

    comment = comment_service.add_comment(task_id, content)

    updated_content = "Updated comment."
    updated_comment = comment_service.update_comment(comment["id"], updated_content)

    assert updated_comment["content"] == updated_content

def test_update_comment_not_found(comment_service):
    with pytest.raises(ValueError) as exc:
        comment_service.update_comment("Invalid-id","new content")
    
    assert str(exc.value) == "Comment not found"

def test_delete_comment_success(comment_service):
    task_id = "task-123"
    content = "Comment to be deleted."

    comment = comment_service.add_comment(task_id, content)

    # Now delete the comment
    comment_service.delete_comment(comment["id"])


def test_delete_comment_not_found(comment_service):
    with pytest.raises(ValueError) as exc:
        comment_service.delete_comment("invalid-id")
    
    assert str(exc.value) == "Comment not found"