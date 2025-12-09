def wordFrequencyScore(page, query):
  query_words = query.split(" ")
  score = 0
  
  for query_word in query_words:
    for word in page["words"]:
      if word == query_word:
        score += 1
  
  return score 

def documentLocationScore(page, query):
  query_words = query.split(" ")
  score = 0
  
  for query_word in query_words:
    found = False
    
    for i in range(len(page["words"])):
      word = page["words"][i]
      
      if word == query_word:
        score += i + 1
        
        found = True
        break
    
    if not found:
      score += 100_000
  
  return score