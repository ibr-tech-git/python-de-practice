"""
open-meteo.com — Live Weather & Air Quality (no API key needed)

  
open.er-api.com / coingecko.com — Live Currency (USD→INR) & Crypto prices

  
github.com/public-apis/public-apis — 1,000+ free APIs ki list (Finance, Sports, News, etc.)

"""


import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=20.5537&longitude=74.5288&current_weather=true"

response = requests.get(url=url)

print("Status : ", response.status_code)


json_data = response.json()

weather = json_data.get("current_weather", {})

temperature = weather.get("temperature","N/A")
windspeed = weather.get("windspeed","N/A")

print("Temperature : ", temperature)
print("Wind Speed : " , windspeed)




