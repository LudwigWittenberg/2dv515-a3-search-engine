class HashMap:
  def __init__(self, content):
    self.content = content
    self.hashMap = {}
    
  def generate_hashMap(self):
    for word in self.content:
      self._get_id_for_word(word)
      
    print(self.hashMap)
    return self.hashMap
      
  def _get_id_for_word(self, word):
    if word in self.hashMap or word is " ":
      return self.hashMap.get(word)
    else:
      id = len(self.hashMap)
      
      self.hashMap[word] = id