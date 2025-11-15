# estimated_reach.py
followers = int(input("Followers: "))
followers_per_person = float(input("Followers per Person: "))
percent = float(input("Percent (e.g. enter 10 for 10%): "))

effective_per_person = followers_per_person * (percent / 100.0)
total_estimated_reach = int(followers * effective_per_person)

print("Total Estimated Reach =", total_estimated_reach)
