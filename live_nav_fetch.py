import requests
import pandas as pd

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

data = response.json()

df = pd.DataFrame(data['data'])

df.to_csv("nav_data.csv", index=False)

print("CSV File Saved Successfully")