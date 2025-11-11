price = float(input("Price of food: "))

tip = price * 0.18
print(f"tip is {tip:.2f}")
              
tax = price * 0.07
print(f"tax is {tax:.3f}")

total = price + tip + tax
print(f"Total is {total:.2f}")
    
