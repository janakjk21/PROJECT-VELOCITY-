from fastapi.routing import APIRouter

from new_python_project.web.api import monitoring

api_router = APIRouter()
api_router.include_router(monitoring.router)
