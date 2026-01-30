# llm/reasoner.py
def reason(event, tags, anomaly_score, graph):
    context = f"""
    Event with tags: {tags}
    Anomaly score: {anomaly_score}
    Connected nodes: {graph.query_neighbors(event['host'])}
    """

    # placeholder logic before LLM training
    if anomaly_score > 0.8 and "Credential_Access" in tags:
        return "CONFIRMED_THREAT", "High"
    elif anomaly_score > 0.5:
        return "SUSPICIOUS", "Medium"
    else:
        return "FALSE_POSITIVE", "Low"
