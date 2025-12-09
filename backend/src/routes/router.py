from fastapi import APIRouter, Query
from controllers.homecontroller import HomeController

router = APIRouter()

home_controller = HomeController()

@router.get("/")
def search(search: str = Query(...), amount: int = Query(default=5)):
  return home_controller.search(search, amount)