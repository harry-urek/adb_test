import { useEffect, useState } from "react";
import { getTodos, createTodo } from "../api/todos";
import { orderTodosByStoredIds, storeTodoId } from "../utils";

export function useTodos() {
    const [todos, setTodos] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    async function loadTodos() {
        try {
            setLoading(true);
            const data = await getTodos();
            const orderedData = orderTodosByStoredIds(data);
            setTodos(orderedData);
            setError("");

        } catch (err) {
            setError(err.message || "Failed to load todos");
        } finally {
            setLoading(false);
        }
    }

    async function addTodo(description) {
        try {

            const newTodo = await createTodo(description);
            storeTodoId(newTodo.id);
            await loadTodos();
        } catch (err) {
            setError(err.message || "Failed to add todo");
        }
    }

    useEffect(() => {
        loadTodos();
    }, []);

    return { todos, loading, error, addTodo };
}