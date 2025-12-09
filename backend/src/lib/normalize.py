def normalize(scores, smallIsBetter):
  if (smallIsBetter):
    min_val = min(scores)
    
    for i in range(len(scores)):
      scores[i] = min_val / max(scores[i], 0.00001)
  else:
    max_val = max(scores)
    
    max_val = max(max_val, 0.00001)
    
    for i in range(len(scores)):
      scores[i] = scores[i] / max_val