def calculate_risk(ai_prob, metadata_score):
    final_score = (ai_prob * 0.7) + (metadata_score * 0.3)

    if final_score > 80:
        return "CRITICAL", 95
    elif final_score > 60:
        return "HIGH", 85
    elif final_score > 40:
        return "MEDIUM", 75
    else:
        return "LOW", 65