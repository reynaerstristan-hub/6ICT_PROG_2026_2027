import requests, json

url = "https://api.adviceslip.com/advice/search/api"
response_json = requests.get(url).json()

with open(r"C:\Users\trist\OneDrive - MOSA-RT\2026-2027\programeren\6ICT_PROG_2026_2027\hfst_4 API\oefenmee\advies.json", "w") as fp:
     json.dump(response_json, fp)

print("Hier is wat wijsheid over API's...") 

print(response_json["slips"][0]["advice"]) 
