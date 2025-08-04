from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference

from app.routes.users import user_router
from app.settings import settings

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    docs_url=settings.DOC_URL,
    redoc_url=settings.REDOC_URL,
)

app.include_router(user_router)


@app.get("/scalar")
async def scalar_html():
    if app.openapi_url is None:
        raise ValueError("open_api_url is None")
    return get_scalar_api_reference(openapi_url=app.openapi_url, title=app.title)
