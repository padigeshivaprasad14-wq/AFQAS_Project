
import re

KB = [
    (
        "disease_management",
        [
            "disease", "spots", "yellow leaves", "leaf",
            "fungus", "pest", "bollworm"
        ],
        "Describe the crop, plant age and symptoms, and upload a clear photo if possible. This chatbot cannot confirm a diagnosis. Verify treatment with a local agricultural officer or KVK."
    ),

    (
        "irrigation",
        [
            "water", "irrigation", "watering",
            "soil moisture", "dry soil"
        ],
        "Irrigation depends on crop, growth stage, soil and rainfall. Check root-zone moisture and local weather. Share crop, soil type and location for more context."
    ),

    (
        "fertilizer",
        [
            "fertilizer", "fertiliser", "urea",
            "nutrient", "npk", "manure"
        ],
        "Fertilizer choice and dose depend on crop, growth stage and soil-test results. Follow a current soil-test recommendation; do not guess a dose."
    ),

    (
        "weather",
        [
            "weather", "rain", "rainfall",
            "temperature", "forecast", "wind"
        ],
        "Use the Weather Advisory page to check current conditions for your city."
    ),

    (
        "market_price",
        [
            "market", "price", "mandi", "sell", "rate"
        ],
        "Prices vary by mandi, date, crop variety and quality. Check current official mandi/Agmarknet data before deciding."
    ),

    (
        "crop_selection",
        [
            "which crop",
            "crop selection",
            "suitable crop",
            "what to grow",
            "season",
            "grow cotton",
            "best crop",
            "recommend crop",
            "which crop to grow",
            "crops for this season",
            "crop recommendation"
        ],
        "Crop suitability depends on season, water, soil, climate and market access. Share your location, soil type and irrigation availability."
    )
]


def get_advisory(question):

    q = re.sub(r"[^a-z0-9\s]", " ", question.lower())

    best = None
    score = 0

    for intent, keywords, answer in KB:

        n = sum(1 for k in keywords if k in q)

        if n > score:
            best = (intent, answer)
            score = n

    if best:
        return best[1], best[0]

    return (
        "Please include crop name, location and the farming issue. Verify important treatment decisions with a qualified local agricultural expert.",
        "general_agriculture"
    )
