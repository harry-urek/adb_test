from datetime import datetime
import logging

from .db import DBManager
from bson import ObjectId


class TodoService:
    logger = logging.getLogger("Todo_Service")

    def __init__(self):
        self._db = DBManager().get_db_instance()

    def _serialize(self, todo):
        created_at = todo.get("created_at")
        if isinstance(created_at, datetime):
            created_at = created_at.isoformat()
        return {"id": str(todo["_id"]), "description": todo.get("description"), "completed": todo.get("completed", False), "created_at": created_at}

    def _to_obj_id(self, id_str):
        try:
            return ObjectId(id_str)
        except Exception as e:
            self.logger.error(f"Invalid ID format: {id_str}")
            raise ValueError("Invalid ID format") from e

    def get_todos(self):
        try:
            todos = list(self._db['todos'].find())
            self.logger.info("Fetched all todos successfully.")
            return [self._serialize(todo) for todo in todos]
        except Exception as e:
            self.logger.error(f"Error fetching todos: {str(e)}")
            raise

    def add_todo(self, todo_data):
        try:
            description = todo_data.get("description", "").strip()
            if not description or not isinstance(todo_data, dict):
                raise ValueError("Todo data must be a dictionary.")
            todo = {
                "description": description,
                "completed": False,
                "created_at": datetime.utcnow(),
            }
            todos_collection = self._db['todos']
            result = todos_collection.insert_one(todo)
            self.logger.info(f"Added new todo with id: {result.inserted_id}")
            return self._serialize(todo)
        except Exception as e:
            self.logger.error(f"Error adding todo: {str(e)}")
            raise
