try:
	number = int(input("Enter a Number: "))
	result = 100 / number
	print(result)

except ValueError:
	print("Enter a Valid Number: ")

except ZeroDivisionError:
	print("Error: Division by 0 is not possible")

finally:
	print("Program Finished")
