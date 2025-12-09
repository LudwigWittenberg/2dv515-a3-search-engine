class PercentHelper:
  def __init__(self, pages):
    self.total_pages = len(pages)
    self.current_page_number = 0
    
  def _calculate_percent(self):
    return self.current_page_number / self.total_pages
  
  def add_page(self):
    self.current_page_number += 1
    print(self._calculate_percent, "%")