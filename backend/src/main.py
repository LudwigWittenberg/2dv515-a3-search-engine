import os
import asyncio
from db import db
from lib.hashMap import HashMap
from lib.query import query

# async def init():
#   await db.connect_to_database()
  
# asyncio.run(init())

# paths = {
#     "games": os.path.join(os.path.dirname(__file__), "data", "Games"),
#     "programming": os.path.join(os.path.dirname(__file__), "data", "Programming"),
# }

# pages = []

# for path in paths.items():
#   category = path[0]
#   doc_paths = path[1]
  
#   docs = os.listdir(doc_paths)


#   contentInDB = db.get_pages()
  
#   if (len(contentInDB) == 0):
#     for title in docs:
#       print(title)
#       docPath = os.path.join(os.path.dirname(__file__), "data", category, title)
      
#       file = open(docPath)
#       file_content = file.read()
      
#       words = file_content.split(" ")
      
#       words = [word for word in words if word != " "]
      
#       hashMap = HashMap(words)
      
#       page_dic = {
#         "title": title,
#         "categroy": category,
#         "content": file_content,
#         "words": words,
#         "hashMap": hashMap.generate_hashMap() 
#       }
      
#       pages.append(page_dic)
      
#     db.insert_pages(pages)

# QUERY = 'super mario'

# print("################################")
# print(f"# Test with query: {QUERY}")
# print("################################")

# result = query(QUERY)[:5]

# for page in result:
#   print(f"Title: {page["page"]["title"]}")
#   print(f"Score: {page["score"]}")
#   print("----------------------------------")
  