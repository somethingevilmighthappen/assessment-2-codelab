# ================ Vending Machine Menu ================ (displaying product info)
print("Welcome to my vending machine!\n")
print("product price code")
print("Kitkat $2 1111")
print("Coke $3 2222")
print("Lays 2$ 3333")
print("your balance is 10$")

# make a variable for products
# list of variables
kitkatPrice = 2
cokePrice = 3
laysPrice = 2
#ask user to type a code
print("Type a product code to continue...")

# use an int(input()) function to save responses in a variable
# its called userCode

userCode = int(input())

# going to use an if condition to check if the userCode is equal to 1111, if true it should print: you picked kitkat. pay up 2$ or something similar
if userCode == 1111:
    print("You picked Kitkat. Please insert 2$.")

# now ill use an elif condition to check if the userCode is 2222, if true it will print: you picked coke woaw. give me 3$. side note I need to add another variable for the coke price

elif userCode == 2222:
  print("You picked Coke. Please insert 3$.")
elif userCode == 3333:
  print("You picked Lays. Please insert 2$.")
else:
  print("Invalid code.")