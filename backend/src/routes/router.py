from fastapi import APIRouter, Query
from controllers.homecontroller import HomeController

router = APIRouter()

home_controller = HomeController()

@router.get("/")
def read_root():
  return { "message": "Hello, Welcome to the backend!" }

@router.get("/search")
def search(search: str = Query(...), amount: int = Query(default=5)):
  return home_controller.search(search, amount)