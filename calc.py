num_1 = float(input("Enter your first number:"))
operator = input("an operator:")
num_2 = float(input("Enter your second number:"))
dialogue ="i have summarized your input and output as follows:"

if operator == "+":
    result = num_1 + num_2

elif operator =="-":
    result = num_1 - num_2
elif operator == "*":
    result = num_2 * num_1
elif operator =="/" :
    if num_2 !=0:
        result = num_1 / num_2 
    else:
        result = "huezi divide na zero" 

else:
    result ="invalid operator"

print(f"{dialogue} {num_1} {operator}{num_2} = {result}")


