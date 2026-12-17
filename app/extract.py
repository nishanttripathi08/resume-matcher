import re

# adds all skills from skills.txt into a list for later use
def load_skills():
    skills = []
    # path for skills.txt
    path = "app/data/skills.txt"
    with open(path) as f:
        # loop through all skills and add to list
        for line in f:
            skills.append(line.lower().strip())
    return skills

def extract_skills(text):
    text = text.lower()
    found = set()
    skills = load_skills()
    for skill in skills:
        pattern = r"(?<![\w+#])" + re.escape(skill) + r"(?![\w+#])"
        # add skill if found in text
        if re.search(pattern, text):
            found.add(skill)
    return found

print(extract_skills("I know JavaScript and C++"))