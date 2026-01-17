import re

def clean_text(text: str) -> str:
    """
    Basic text cleaning:
    - Remove extra spaces
    - Remove special characters
    """
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\w\s.,]', '', text)
    return text.strip()
