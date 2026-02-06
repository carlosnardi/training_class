class Restaurant:
  def __init__(self, name, category):
    self.name = name
    self.category = category
    self.status = False
  def __str__(self):
    return f'{self.name} | {self.category}

restaurant_pizza = Restaurant('Pizza Place', 'Pizza')
# restaurant_pizza.name = 'Pizza   Place'
# restaurant_pizza.category = 'Pizza'

print(vars(restaurant_pizza))

