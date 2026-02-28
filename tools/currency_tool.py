import requests
from langchain.tools import tool
import os
from dotenv import load_dotenv

load_dotenv()

EXCHANGE_API_KEY = os.getenv("EXCHANGE_API_KEY")

@tool
def convert_currency(amount: float, from_currency: str, to_currency: str) -> str:
    """
    Convert currency from one type to another.
    Example: Convert 100 USD to INR
    """

    if not EXCHANGE_API_KEY:
        return "Exchange API key not configured."

    url = f"https://v6.exchangerate-api.com/v6/{EXCHANGE_API_KEY}/pair/{from_currency}/{to_currency}/{amount}"

    try:
        response = requests.get(url)
        data = response.json()

        if data.get("result") != "success":
            return f"Error: {data.get('error-type', 'Unable to fetch rate')}"

        converted_amount = data.get("conversion_result")

        return f"{amount} {from_currency.upper()} is equal to {converted_amount} {to_currency.upper()}"

    except Exception as e:
        return f"Error: {str(e)}"