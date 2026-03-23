import requests

CLIENT_ID = "215650"
CLIENT_SECRET = "YOUR_CLIENT_SECRET"  # fill in your client secret
REFRESH_TOKEN = "YOUR_REFRESH_TOKEN"  # fill in your refresh token

# Get fresh access token
token_resp = requests.post("https://www.strava.com/oauth/token", data={
    "client_id": CLIENT_ID,
    "client_secret": CLIENT_SECRET,
    "refresh_token": REFRESH_TOKEN,
    "grant_type": "refresh_token",
})
token_resp.raise_for_status()
access_token = token_resp.json()["access_token"]

# Fetch all activities (paginated)
headers = {"Authorization": f"Bearer {access_token}"}
all_activities = []
page = 1
while True:
    resp = requests.get(
        "https://www.strava.com/api/v3/athlete/activities",
        headers=headers,
        params={"per_page": 200, "page": page},
    )
    resp.raise_for_status()
    batch = resp.json()
    if not batch:
        break
    all_activities.extend(batch)
    page += 1

# Filter for Surf and Stand Up Paddleboarding
TARGET_TYPES = {"Surfing", "StandUpPaddling"}
surf_seconds = 0
sup_seconds = 0
surf_count = 0
sup_count = 0

for a in all_activities:
    sport = a.get("sport_type") or a.get("type", "")
    if sport == "Surfing" or a.get("type") == "Surfing":
        surf_seconds += a.get("moving_time", 0)
        surf_count += 1
    elif sport == "StandUpPaddling" or a.get("type") == "StandUpPaddling":
        sup_seconds += a.get("moving_time", 0)
        sup_count += 1

def fmt(seconds):
    h, m = divmod(seconds // 60, 60)
    return f"{h}h {m}m"

print(f"Total activities fetched: {len(all_activities)}")
print()
print(f"Surf: {surf_count} activities, {fmt(surf_seconds)} total moving time")
print(f"Stand Up Paddle: {sup_count} activities, {fmt(sup_seconds)} total moving time")
print(f"Combined: {fmt(surf_seconds + sup_seconds)}")

# Show unique sport types for debugging
types = sorted(set((a.get("sport_type", ""), a.get("type", "")) for a in all_activities))
print("\nAll activity types found:")
for sport_type, atype in types:
    print(f"  sport_type={sport_type}, type={atype}")
