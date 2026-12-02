import requests,json
teller = 1
url = "https://v2.jokeapi.dev/joke/Any?amount=3"


# Bepaal of de grap uit 1 of 2 delen bestaat.


response_json = requests.get(url).json() # Haal JSON uit response.
with open(r"6ICT_PROG_2026_2027\hfst_4 API\oefenmee\jokes.json", "w") as fp:
    json.dump(response_json, fp)

for grap in response_json["jokes"]:
    #bepaalt als grap uit 1 of 2 delen bestaat
    if ("joke" in grap):
        print(grap["joke"])     # De grap
    else:
        print(grap["setup"])    # De setup
        print(grap["delivery"]) # De punchline
        
        
    



