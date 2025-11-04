# While loop = used to repeat a block of code as long as a condition remain 'true'
#            We re-check the condition at the end of the loop



name = input("Enter your name: ")

while name == "":
   name = input("Enter your name: ")


print(f"Hello {name}")