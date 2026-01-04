import './App.css';

import { useTodos } from './hooks/useTodos';
import { useState } from 'react';
export function App() {
  const { todos, loading, error, addTodo } = useTodos();
  const [description, setDescription] = useState("");
  function handleSubmit(e) {
    e.preventDefault();
    if (!description.trim()) return;

    addTodo(description);
    setDescription("");
  }
  return (
    <div className="app-shell">
      <header className="app-header">
        <p className="eyebrow">Minimal TODOs</p>
        <h1>Things to get done</h1>
        <p className="lede">Add a task, check the timestamp, keep it moving.</p>
      </header>
      <main className="content-grid">
        <section className="card">
          <div className="card-header">
            <h2>List of TODOs</h2>
            {loading && <span className="status">Loading…</span>}
            {error && <span className="status error">Could not load</span>}
          </div>
          <ul className="todo-list">
            {todos.map(todo => (
              <li key={todo.id} className="todo-item">
                <strong>{todo.description}</strong>
                <span className="timestamp">{new Date(todo.created_at).toLocaleString()}</span>
              </li>
            ))}
            {!todos.length && !loading && <li className="empty">Nothing here yet.</li>}
          </ul>
        </section>
        <section className="card">
          <h2>Create a ToDo</h2>
          <form onSubmit={handleSubmit} className="form-stack">
            <label htmlFor="todo">ToDo</label>
            <input
              id="todo"
              type="text"
              placeholder="Ship a tiny improvement"
              value={description}
              onChange={e => setDescription(e.target.value)}
            />
            <button type="submit">Add ToDo</button>
          </form>
        </section>
      </main>
    </div>
  );
}

export default App;
