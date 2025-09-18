from fastapi import FastAPI   
from routes.items import router as items_router
from routes.users import router as users_router

app = FastAPI()

app.include_router(items_router, prefix="/v1", tags=["items"])
app.include_router(users_router, prefix="/v1", tags=["users"])

