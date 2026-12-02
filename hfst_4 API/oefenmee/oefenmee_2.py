import requests,json

url = "https://api.chucknorris.io/jokes/random"
response = requests.get(url)

print(response)        # <Response [200]>
print(response.json()) # Data in JSON-formaat
print("#"*40) # Scheiding in opdrachtprompt

response_json = response.json()
print(response_json["updated_at"]) # Print tijd van update.


with open(r"C:\Users\trist\OneDrive - MOSA-RT\2026-2027\programeren\6ICT_PROG_2026_2027\hfst_4 API\oefenmee\oefenmee2.json", "w") as fp:
    json.dump(response_json, fp)