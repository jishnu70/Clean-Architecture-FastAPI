from fastapi import FastAPI, Response
from contextlib import asynccontextmanager
import logging
from src.presentation.routes.auth_routes import authRouter
from src.presentation.routes.task_routes import taskRouter
from src.infrastructure.database.connection import close_db, init_db

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield
    close_db()

app = FastAPI(title="Clean Architecture",lifespan=lifespan)

app.include_router(authRouter)
app.include_router(taskRouter)

@app.get("/")
def root():
    return Response(content="Server is online")
