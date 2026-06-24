import os

from google import genai

API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY) if API_KEY else None


def _fallback_response(item):
    normalized_item = (item or "").strip().lower()

    if not normalized_item:
        return "Please enter a waste item to classify."

    if any(keyword in normalized_item for keyword in ["banana", "apple", "orange", "peel", "food", "vegetable", "compost"]):
        return (
            "Category: Wet Waste\n"
            "Recyclable: No\n"
            "Recommendation: Use for composting"
        )

    if any(keyword in normalized_item for keyword in ["plastic", "bottle", "cup", "bag", "wrapper", "container", "foam"]):
        return (
            "Category: Dry Waste\n"
            "Recyclable: Yes\n"
            "Recommendation: Place in the recycling bin"
        )

    if any(keyword in normalized_item for keyword in ["battery", "charger", "phone", "laptop", "electronics", "wire"]):
        return (
            "Category: E-Waste or Hazardous Waste\n"
            "Recyclable: Special Recycling\n"
            "Recommendation: Take it to an authorized e-waste or hazardous waste center"
        )

    if any(keyword in normalized_item for keyword in ["glass", "jar", "metal", "can"]):
        return (
            "Category: Dry Waste\n"
            "Recyclable: Yes\n"
            "Recommendation: Send for recycling if accepted by your local facility"
        )

    return (
        "Category: Unknown\n"
        "Recyclable: Check local guidelines\n"
        "Recommendation: Dispose according to local waste rules"
    )


def classify_unknown_item(item):
    normalized_item = str(item or "").strip()

    if not normalized_item:
        return "Please enter a waste item to classify."

    try:
        if client is None:
            raise RuntimeError("GEMINI_API_KEY is not set")

        prompt = f"""
        Classify this waste item: {normalized_item}

        Return:
        Category
        Recyclable
        Recommendation
        """

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        result_text = getattr(response, "text", None)
        if result_text:
            return result_text.strip()

    except Exception:
        return _fallback_response(normalized_item)

    return _fallback_response(normalized_item)