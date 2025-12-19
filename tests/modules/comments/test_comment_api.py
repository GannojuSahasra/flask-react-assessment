
def test_add_comment_api_success(client):
    task_id = "task-1"
    payload = {
        "content": "This is a test comment."
    }
    
    response = client.post(
        f"/tasks/{task_id}/comments",
        json=payload
    )

    assert response.status_code == 201

    data = response.get_json()
    assert data["task_id"] == task_id
    assert data["content"] == payload["content"]
    assert "id" in data

def test_add_comment_api_empty_content(client):
    task_id = "task-1"
    payload = {
        "content": ""  # empty content
    }

    response = client.post(
        f"/tasks/{task_id}/comments",
        json=payload
    )

    assert response.status_code == 400

    data = response.get_json()
    # assert data["error"] == "Comment content cannot be empty."
    assert "error" in data

def test_update_comment_api_success(client):
    # First, add a comment to update
    create_response = client.post(
        "/tasks/task-1/comments",
        json = {"content": "original comment"}

    )

    comment_id = create_response.get_json()["id"]
    # update the comment
    update_response = client.put(
        f"/comments/{comment_id}",
        json = {"content" : "updated comment"}

    )

    assert update_response.status_code == 200

    data = update_response.get_json()
    assert data["content"] == "updated comment"

def test_update_comment_api_not_found(client):
    response = client.put(
        "/comments/invalid-id",
        json = {"content":"updated comment"}
    )

    assert response.status_code == 400

    data = response.get_json()
    assert "error" in data

def test_delete_comment_api_success(client):
    # first create a comment to delete
    create_response = client.post(
        "/tasks/task-1/comments",
        json = {"content":"comment to delete"}
    )
    comment_id = create_response.get_json()["id"]

    # delete the comment
    delete_response = client.delete(
        f"/comments/{comment_id}"
    )

    assert delete_response.status_code == 200

    data = delete_response.get_json()
    assert data["message"] == "Comment deleted successfully"

def test_delete_comment_api_not_found(client):
    response = client.delete(
        "/comments/invalid-id"
    )

    assert response.status_code == 404

    data = response.get_json()
    assert "error" in data


