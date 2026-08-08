try:
    a = int(input("enter number 1:"))
    b = int(input("enter number 2:"))

    result = a/b
    print("result is :", result)

except ValueError:
    print("please enter valid value!")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except Exception as e:
    print("an unexpected error occured !", e)

finally:
    print("execution complete.")