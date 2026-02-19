import requests

games = [
    { "title": "Hollow Knight", "studio": "Team Cherry", "release_year": 2017 },
    { "title": "Celeste", "studio": "Matt Makes Games", "release_year": 2018 },
    { "title": "Stardew Valley", "studio": "ConcernedApe", "release_year": 2016 },
    { "title": "Undertale", "studio": "Toby Fox", "release_year": 2015 },
    { "title": "Hades", "studio": "Supergiant Games", "release_year": 2020 },
    { "title": "Dead Cells", "studio": "Motion Twin", "release_year": 2018 },
    { "title": "The Witness", "studio": "Jonathan Blow", "release_year": 2016 },
    { "title": "Inside", "studio": "Playdead", "release_year": 2016 },
    { "title": "Limbo", "studio": "Playdead", "release_year": 2010 },
    { "title": "Slay the Spire", "studio": "MegaCrit", "release_year": 2019 },
    { "title": "Oxenfree", "studio": "Night School Studio", "release_year": 2016 },
    { "title": "Cuphead", "studio": "Studio MDHR", "release_year": 2017 },
    { "title": "Papers, Please", "studio": "Lucas Pope", "release_year": 2013 },
    { "title": "Hyper Light Drifter", "studio": "Heart Machine", "release_year": 2016 },
    { "title": "A Short Hike", "studio": "Adam Robinson-Yu", "release_year": 2019 },
    { "title": "Fez", "studio": "Polytron", "release_year": 2012 },
    { "title": "Spiritfarer", "studio": "Thunder Lotus Games", "release_year": 2020 },
    { "title": "Gris", "studio": "Nomada Studio", "release_year": 2018 },
    { "title": "Braid", "studio": "Jonathan Blow", "release_year": 2008 },
    { "title": "Journey", "studio": "thatgamecompany", "release_year": 2012 }
]

url = "http://localhost:9200/games/_doc"
auth = ('elastic', 'changeme')

for game in games:
    response = requests.post(url, json=game, auth=auth)
    if response.status_code in [200, 201]:
        print(f"Document ajouté : {game['title']}")
    else:
        print(f"Erreur pour {game['title']} : {response.status_code} {response.text}")
