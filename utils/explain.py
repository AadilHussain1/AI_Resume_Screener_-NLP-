def explain_result(missing_skills):
    if not missing_skills:
        return "Excellent match. No major skill gaps."
    return f"Missing skills: {', '.join(missing_skills)}"