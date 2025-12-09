from db import db
from lib.normalize import normalize
from lib.scoreCalculator import wordFrequencyScore

def query(search_query):
  result = []
  scores = {
    "content": [],
    "location": []
  }
  pages = db.get_pages()
  
  for i in range(len(pages)):
    page = pages[i]
    
    scores["content"].append(wordFrequencyScore(page, search_query))
    # scores["location"].append(get_doc_location_score(page, search_query))
    
  normalize(scores["content"], False)
  # normalize(scores["location"], True)
  
  for i in range(len(pages)):
    page = pages[i]
    
    if scores["content"][i] > 0:
      score = _calculateScore(scores, i)
      
      score_dic = {
        "page": page,
        "score": score
      }
      
      result.append(score_dic)
      
  result.sort(key=lambda x: x["score"], reverse=True)
  
  return result
  
  
def _calculateScore(scores, index):
  return 1.0 * scores["content"][index]