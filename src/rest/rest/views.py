from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import logging


from .services import TodoService

logger = logging.getLogger(__name__)


class TodoListView(APIView):

    def get(self, request):
        # Get ALL todos
        # add logs
        # add try catch block
        try:
            service = TodoService()
            todos = service.get_todos()

            logger.info("Fetched %d todos", len(todos))
            return Response(todos, status=status.HTTP_200_OK)

        except Exception as e:
            logger.exception(f"Failed to fetch todos: {str(e)}")
            return Response(
                {"error": "Failed to fetch todos"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def post(self, request):
        # Add try catch block
        # add logs
        # get instance of db under that try catch block
        # validate the incoming data
        # insert into db
        try:
            payload = request.data.get("todo")

            if not isinstance(payload, dict):
                logger.error(f"Invalid todo format: {payload}")
                return Response(
                    {"error": "Invalid todo format"},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            service = TodoService()
            todo_id = service.add_todo(payload)
            return Response({"id": todo_id}, status=status.HTTP_201_CREATED)
        except ValueError as e:
            logger.warning("Todo creation failed: %s", str(e))
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST,
            )
        except Exception as e:
            logger.exception(f"Failed to add todo: {str(e)}")
            return Response(
                {"error": "Failed to add todo"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
