const STORAGE_KEY = "todo_order";

export function getStoredOrder() {
    try {
        return JSON.parse(localStorage.getItem(STORAGE_KEY)) || [];
    } catch {
        return [];
    }
}

export function storeTodoId(id) {
    const order = getStoredOrder();
    order.push(id);
    localStorage.setItem(STORAGE_KEY, JSON.stringify(order));
}

export function orderTodosByStoredIds(todos) {
    const order = getStoredOrder();

    if (!order.length) return todos;

    const todoMap = new Map();
    todos.forEach(todo => todoMap.set(todo.id, todo));

    const ordered = [];
    order.forEach(id => {
        if (todoMap.has(id)) {
            ordered.push(todoMap.get(id));
            todoMap.delete(id);
        }
    });


    const remaining = Array.from(todoMap.values());

    return [...ordered, ...remaining];
}
