import uvicorn

from new_python_project.settings import settings


def main() -> None:
    """Entrypoint of the application."""
    uvicorn.run(
        "new_python_project.web.application:get_app",
        workers=settings.workers_count,
        host=settings.host,
        port=settings.port,
        reload=settings.reload,
        log_level=settings.log_level.value.lower(),
        factory=True,
    )


if __name__ == "__main__":
    main()
