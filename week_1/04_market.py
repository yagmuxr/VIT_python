products = {"apple": 3, "banana": 5, "bread": 2, "milk": 4}
answer = input(f"Welcome to the market! What product would you like to buy? We have {list(products.keys())} :")
total_price = 0
basket = []
for ans in answer.split(" "):
    if ans in products:
        total_price += products[ans]
        basket.append(ans)
        print(f"{ans} costs {products[ans]} dollars.")
    else:
        print(f"Sorry, we don't have {ans}.")
print(f"Your basket contains: {basket}")   
print(f"Your total price is: {total_price}")

