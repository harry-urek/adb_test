const API = "http://localhost:8000";

export async function getTodos() {
    const response = await fetch(`${API}/todos/`);
    if (!response.ok) {
        throw new Error("Failed to get todos");
    }
    return await response.json();
}


export async function createTodo(description) {
    const response = await fetch(`${API}/todos/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            todo: { description },
        }),
    });
    if (!response.ok) {
        throw new Error("Failed to create todo");
    }
    return response.json();
}