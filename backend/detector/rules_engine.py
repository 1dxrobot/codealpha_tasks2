def evaluate_rules(features):
    score = 0

    if features["length"] > 75:
        score += 2
    if features["num_hyphens"] > 3:
        score += 2
    if features["has_ip"]:
        score += 3
    if not features["https"]:
        score += 2
    if features["suspicious_words"]:
        score += 2
    if features["subdomain_count"] > 2:
        score += 2

    return min(score, 10)
