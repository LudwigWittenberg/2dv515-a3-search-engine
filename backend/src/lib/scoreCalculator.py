def wordFrequencyScore(page, query):
  query_words = query.split(" ")
  score = 0
  
  for query_word in query_words:
    for word in page["words"]:
      if word == query_word:
        score += 1
  
  return score 

# def documentLocationScore(self, page, query):
  # query_words = query.split(" ")
  # score = 0
  
  # for query_word in query_words:
  #   found = False
    
  #   for i in range(len(page["words"])):