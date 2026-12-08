
def test_create_task(client):
    response = client.post(
        "/api/tasks/",
        json={
            "title": "Learn Azure DevOps",
            "description": "Build YAML pipeline",
        },
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Learn Azure DevOps"
    assert response.json()["completed"] is False


def test_get_tasks(client):
    client.post(
        "/api/tasks/",
        json={"title": "Learn Docker"},
    )

    response = client.get("/api/tasks/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Learn Docker"


def test_update_task(client):
    created = client.post(
        "/api/tasks/",
        json={"title": "Learn Kubernetes"},
    )

    task_id = created.json()["id"]

    response = client.put(
        f"/api/tasks/{task_id}?completed=true"
    )

    assert response.status_code == 200
    assert response.json()["completed"] is True


def test_delete_task(client):
    created = client.post(
        "/api/tasks/",
        json={"title": "Learn Terraform"},
    )

    task_id = created.json()["id"]

    response = client.delete(f"/api/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "Task deleted successfully"


def test_update_nonexistent_task(client):
    response = client.put("/api/tasks/99999?completed=true")

    assert response.status_code == 404


def test_delete_nonexistent_task(client):
    response = client.delete("/api/tasks/99999")

    assert response.status_code == 404

