

const API = "http://localhost:8000/api/tasks/";

async function loadTasks() {
    const response = await fetch(API);
    const tasks = await response.json();

    const list = document.getElementById("taskList");
    list.innerHTML = "";

    tasks.forEach(task => {
        const item = document.createElement("li");

        const title = document.createElement("span");
        title.textContent =
            `${task.title} - ${task.description || ""} ` +
            (task.completed ? "(Completed)" : "(Pending)");

        const completeButton = document.createElement("button");
        completeButton.textContent = "Complete";
        completeButton.onclick = async () => {
            await fetch(`${API}${task.id}?completed=true`, {
                method: "PUT"
            });
            loadTasks();
        };

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.onclick = async () => {
            await fetch(`${API}${task.id}`, {
                method: "DELETE"
            });
            loadTasks();
        };

        item.append(title, completeButton, deleteButton);
        list.appendChild(item);
    });
}

document.getElementById("taskForm").addEventListener("submit", async event => {
    event.preventDefault();

    const title = document.getElementById("title").value;
    const description = document.getElementById("description").value;

    await fetch(API, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({title, description})
    });

    event.target.reset();
    loadTasks();
});

loadTasks();


