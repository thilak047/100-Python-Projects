# domain_name = input("Enter your domain name: ")
# your_name = input("Enter your name: ")
# your_favorite_thing = input("Enter your favorite thing: ")
# print("Here is your brand name")
# print(domain_name[0] + your_name[0] + your_favorite_thing[0])

import random

# 1. Setup the "Startup" endings
suffixes = ["ify", "ly", "io", "hub", "flow", "zone", "nexus"]
purpose = input("Enter your purpose like hackathon , business, startup, etc: ")

# 2. Get User Input
favorite_thing = input("What is the core of your business? (e.g., Coffee, Code, Study): ")
name = input("Enter your name: ")

# 3. The Logic: Take the core word and add a suffix
# We strip the word to make sure there are no extra spaces
brand_base = favorite_thing.strip().capitalize()
chosen_suffix = random.choice(suffixes)

brand_name = brand_base + chosen_suffix

print("-" * 20)
print(f"Hello {name}!")
print(f"Your {purpose} brand name is: {brand_name}")
print("-" * 20)

# Sample output :
"""
output 1:
Enter your purpose like hackathon , business, startup, etc: hackathon
What is the core of your business? (e.g., Coffee, Code, Study): innovation 
Enter your name: rayapan
--------------------
Hello rayapan!
Your hackathon brand name is: Innovationnexus
--------------------

output 2:
Enter your purpose like hackathon , business, startup, etc: startup 
What is the core of your business? (e.g., Coffee, Code, Study): Impact     
Enter your name: Sundhar
--------------------
Hello Sundhar!
Your startup brand name is: Impactly
--------------------
"""