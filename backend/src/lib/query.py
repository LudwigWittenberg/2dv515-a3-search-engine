from db import db
from lib.normalize import normalize
from lib.scoreCalculator import wordFrequencyScore, documentLocationScore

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
    scores["location"].append(documentLocationScore(page, search_query))
    
  normalize(scores["content"], False)
  normalize(scores["location"], True)
  
  for i in range(len(pages)):
    page = pages[i]
    
    if scores["content"][i] > 0:
      score = _calculateScore(scores, i)
      
      score_dic = {
       "title": page["title"],
       "wordFreq_score": scores["content"][i],
       "docLocation_score": scores["location"][i],
        "total_score": score
      }
      
      result.append(score_dic)
      
  result.sort(key=lambda x: x["total_score"], reverse=True)
  
  return result
  
def _calculateScore(scores, index):
  return scores["content"][index] + 0.8 * scores["location"][index]