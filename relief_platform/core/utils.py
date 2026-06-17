import json
import random

# Load the JSON once globally (adjust path accordingly)
with open("core/intents.json") as f:
    data = json.load(f)
    intents = data["intents"]

def get_response(tag):
    # Find all responses with the matching tag
    responses = [intent["response"] for intent in intents if intent["tag"].lower() == tag.lower()]
    
    if responses:
        return random.choice(responses)  # Optional: Pick random from similar-tag responses
    return "Sorry, I don't have information about that situation."
