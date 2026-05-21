import os
import json
import ssl
import urllib.parse
import urllib.request
import requests
from dotenv import load_dotenv
from storage import save_search, load_history

def main():

	# Load variables from .env
	load_dotenv()
	API_KEY = os.getenv("OPENWEATHER_API_KEY") #Key saved in .env file is taken here
	#print(API_KEY, ': api key it is')
	city = input('Enter the city name to know the weather: ')
	#print('City name is ', city)
	units = 'metric'

	try:
		#base_url = "https://openweathermap.org"
		base_url = f'https://api.openweathermap.org/data/2.5/weather'

		query_parameters = {
			"q": city,
			"appid": API_KEY,
			"units": units
			}



		#Pass the parameters directly into the request
		response = requests.get(base_url, params=query_parameters)
		#response.raise_for_status()

		#print("Response is ", response, response.raise_for_status())
		data = response.json()

		#print("data is ", data)

		weather_data = {
	            "city": data["name"],
	            "temperature": data["main"]["temp"],
	            "weather": data["weather"][0]["description"],
	            "humidity": data["main"]["humidity"]
	        }
		
		print("Weather data is ", weather_data)

		save_search(city)
		return weather_data
	except requests.exceptions.HTTPError:
		return {"error": "City not found"}
	except requests.exceptions.RequestException:
		return {"error": "Network error occurred"}


'''
	if response.status_code == 200:
		return response.json()
	else:
		return f"Error: {response.status_code}"
		'''


if __name__ == "__main__":
    main()