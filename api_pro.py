import requests
import json

try:
	response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

	response.raise_for_status()

	data = response.json()

	with open("server.json","w") as file:
		json.dump(data, file, indent=4)

	print("Data saved successfully!")

except requests.exceptions.RequestException as e:
	print("Request failed", e)

