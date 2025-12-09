import pymongo
import os
from dotenv import load_dotenv
import logging
from lib.error import Error

class MongoManager:
  def __init__(self):
    load_dotenv()
    
  async def connect_to_database(self):
    logging.info("Connecting to MongoDB.")
    self.client = pymongo.MongoClient(os.getenv('DB_URL'))
    self.db = self.client['search_engine']
    logging.info("Connected to MongoDB.")
    
  async def close_database(self):
    self.client.close()
    logging.info("Closed connection with MongoDB.")    
    
  def get_pages(self):
    page_collection = self.db['pages']
    pages = list(page_collection.find())
    
    if len(pages) == 0:
      raise Error('No blogs found', 404)
      
    for blog in pages:
      blog['_id'] = str(blog['_id'])
      
    return pages
  
  def insert_pages(self, pages):
    page_collection = self.db['pages']
    page_dicts = [{"title": p.title, "category": p.category, "words": p.words} for p in pages]
    page_collection.insert_many(page_dicts)