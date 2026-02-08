def extract_skills(text, skill_list):
    found = []
    for skill in skill_list:
        if skill.lower() in text.lower():
            found.append(skill)

        return list(set(found))