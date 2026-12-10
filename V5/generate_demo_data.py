import os
import pandas as pd

os.makedirs("data", exist_ok=True)

data = {
    "Name": [
        "Demo Person 1",
        "Demo Person 2",
        "Demo Person 3"
    ],
    "DOB": [
        "2004-01-15",
        "2003-06-20",
        "2005-12-23"
    ],
    "Relationship": [
        "Friend",
        "Cousin",
        "Sibling"
    ],
    "Place_of_Stay": [
        "Bengaluru",
        "Davangere",
        "Mysuru"
    ]
}

df = pd.DataFrame(data)

df.to_excel("data/people.xlsx", index=False)

print("Demo birthday dataset generated successfully!")