import pandas as pd

celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32

print(f"{celsius}°C is {fahrenheit}°F")

df = pd.DataFrame({"Celsius": [celsius], "Fahrenheit": [fahrenheit]})
df.to_csv("temperature_log.csv", index=False)

print("Saved to temperature_log.csv")
