celsius = float(input("Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C = {fahrenheit}°F")
if fahrenheit > 100:
    print("Very hot")
elif fahrenheit > 32:
    print("Above freezing")
else:
    print("Freezing or below")