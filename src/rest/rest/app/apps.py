import logging

from django.apps import AppConfig
from ..db import DBManager

logger = logging.getLogger(__name__)


class AppConfig(AppConfig):
    name = "rest.app"

    def ready(self):
        db = DBManager()
        db.get_mongo_client()
