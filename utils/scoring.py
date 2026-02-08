def ats_score(similarity, skill_match_pct):
    return round((0.6 * similarity) + (0.4 * skill_match_pct), 2)
    