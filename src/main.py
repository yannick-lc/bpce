"""
Doc
"""

from google import genai
from pydantic import BaseModel

MODEL = "gemini-2.5-flash"

class DeathInfo(BaseModel):
    """Represents info to be extracted from a death certificate."""
    first_name: str
    last_name: str
    date_of_death: str
    time_of_death: str

def main():
    """Main function"""

    # The client gets the API key from the environment variable `GEMINI_API_KEY`.
    client = genai.Client()

    img = client.files.upload(file="data/actes/1995.jpg")

    instructions = "A partir de cet acte de décès numérisé, extrais le nom, prénom, date et heure de décès du défunt."

    # instructions = "Invente des informations sur un défunt permettant de générer un acte de décès (nom, prénom)."

    config = {
        "response_mime_type": "application/json",
        "response_schema": DeathInfo,
    }

    response = client.models.generate_content(
        model=MODEL,
        contents=[img, instructions],
        # contents=instructions,
        config=config
    )

    print(response.text)
