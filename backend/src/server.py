from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# My Modules
from routes.router import router
from db import db
from contextlib import asynccontextmanager
from db.seed import seedDB

@asynccontextmanager
async def lifespan(app: FastAPI):
    await db.connect_to_database()
    
    seedDB()
    yield
    await db.close_database()

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"], # custom headers
)

# Setup routes
app.include_router(router, prefix="/api")