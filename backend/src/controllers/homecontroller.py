from fastapi import HTTPException
from lib.error import Error
from lib.query import query

class HomeController:
  def search(self, query_str, amount):
    try:
      results = query(query_str)
      return results[:amount]
    except Error as e:
      raise HTTPException(
        status_code=e.code or 500,
        detail=f"Failed to load message"
      )
