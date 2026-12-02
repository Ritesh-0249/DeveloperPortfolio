import json

with open("API/github_profile.json", "r") as file:
    profile = json.load(file)

print("GitHub Profile Summary")
print("Name:", profile.get("name"))
print("Public Repositories:", profile.get("public_repos"))
print("Followers:", profile.get("followers"))
print("Joined:", profile.get("created_at"))
