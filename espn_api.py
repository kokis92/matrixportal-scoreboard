import requests
from pprint import pprint
from datetime import datetime

ESPN_URL = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/teams/gsw"
GSW_LOGO = "https://a.espncdn.com/i/teamlogos/nba/500/gsw.png"

def get_warriors_name():
    """Return info about the Warriors' latest or live game, including logos and scores."""
    try:
        response = requests.get(ESPN_URL, timeout=5)
        data = response.json()
        team = data.get("team", {})
        pprint(team)


        #Try to find next or previous event
        events = team.get("nextEvent", []) or team.get("previousEvent", [])
        event = events[0]
        team_at_name = event.get("name")
        game_date = event.get("date")


        if not events:
            return {"status": "error", "error": "No events found"}

        comp = event["competitions"][0]
        competitors = comp["competitors"]


        # Extract useful info
        home = next(c for c in competitors if c["homeAway"] == "home")
        away = next(c for c in competitors if c["homeAway"] == "away")

        home_name = home["team"]["displayName"]
        away_name = away["team"]["displayName"]














    except Exception as e:
        return {"status": "error", "error": str(e)}

get_warriors_name()




