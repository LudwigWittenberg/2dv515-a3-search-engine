from db import db
import os
from lib.hashMap import HashMap

def seedDB():
  if not _isSeeded():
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
        
        words = file_content.split(" ")
        
        words = [word for word in words if word != " "]
        
        hashMap = HashMap(words)
        
        page_dic = {
          "title": title,
          "categroy": category,
          "content": file_content,
          "words": words,
          "hashMap": hashMap.generate_hashMap() 
        }
        
        pages.append(page_dic)
        
      db.insert_pages(pages)
      
def _isSeeded():
  contentInDB = db.get_pages()
  
  return len(contentInDB) > 0