def sentiment_analyzer(text_to_analyse: str):
    """
    Analyzes sentiment for the given text and returns a simplified dictionary.

    For invalid text or API errors, returns:
        {"label": None, "score": None}
    """
    url = (
        "https://sn-watson-sentiment-bert.labs.skills.network/v1/"
        "watson.runtime.nlp.v1/NlpService/SentimentPredict"
    )
    headers = {
        "grpc-metadata-mm-model-id": "sentiment_aggregated-bert-workflow_lang_multi_stock"
    }
    payload = {"raw_document": {"text": text_to_analyse}}

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
    except requests.RequestException:
        return {"label": None, "score": None}

    if response.status_code != 200:
        return {"label": None, "score": None}

    formatted_response = json.loads(response.text)
    label = formatted_response["documentSentiment"]["label"]
    score = formatted_response["documentSentiment"]["score"]

    return {"label": label, "score": score}