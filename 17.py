try:
    x = int(input("enter number 1:"))
    y = int(input("enter number 2:"))

    result = x/y
    print("result = ",result)

except ZeroDivisionError:
    print("value cant devided by zero!")
except ValueError:
    print("enter valid value!")
except Exception as e:
    print("an unexpected error occured !", e)

finally:
    print("execution succesfully completed.")