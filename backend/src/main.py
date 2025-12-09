import os
import asyncio
from lib.page import Page
from db import db

async def init():
  await db.connect_to_database()
  
asyncio.run(init())

paths = {
    "games": os.path.join(os.path.dirname(__file__), "data", "Games"),
    "programming": os.path.join(os.path.dirname(__file__), "data", "Programming"),
}

pages = []

for path in paths.items():
  category = path[0]
  doc_paths = path[1]
  
  docs = os.listdir(doc_paths)


  for title in docs:
    print(title)
    docPath = os.path.join(os.path.dirname(__file__), "data", category, title)
    
    file = open(docPath)
    file_content = file.read()
    
    page = Page(title, category, file_content)
    pages.append(page)
    
    
    
db.insert_pages(pages)

