#Code is used to properly organize sales data for Len's Slice, a pizza place in the neighborhood

#list of toppings available @ Len's Slice
toppings= ["Pepperoni","Pineapple","Cheese","Sausage","Olives","Anchovies","Mushrooms"]

#prices of each pizza w/ respective toppings
prices= [2, 6, 1, 3, 2, 7, 2]

#prints how many times number 2 pops up in prices list
num_two_dollar_slices= prices.count(2)
print(num_two_dollar_slices)

#length of pizzas list based off num of toppings
num_pizzas= len(toppings)
print(f"We sell {num_pizzas} different kinds of pizza!")

#2D-list of pizza and correlated prices
pizza_and_prices=[
  [2, "Pepperoni"],
  [6, "Pineapple"],
  [1, "Cheese"],
  [3, "Sausage"],
  [2, "Olives"],
  [7, "Anchovies"],
  [2, "Mushrooms"]
]
print(pizza_and_prices)

#prints out pizza and prices list in order of lowest to highest
pizza_and_prices.sort()
print(pizza_and_prices)

#cheapest pizza slice
cheapest_pizza= pizza_and_prices[0]
print(f"Most cheapest pizza is: {cheapest_pizza}.")

#most expensive pizza
priciest_pizza= pizza_and_prices[-1]
print(f"Most expensive pizza is: {priciest_pizza}.")

#very last slice of anchovies pizza so we're removing it from the list
pizza_and_prices.pop()
print(pizza_and_prices)

#new pizza topping is in stock w/ peppers
pizza_and_prices.insert(4, [2.5, "Peppers"]) #inserts new pizza in order of the list
print(pizza_and_prices)

#most cheapest pizza for 3 mice since they have no money
three_cheapest= pizza_and_prices[:3]
print(three_cheapest)