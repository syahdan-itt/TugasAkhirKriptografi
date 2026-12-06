import json
import base64

def base64_urlsafe_encode(data: dict) -> str:
    """
    Encodes data into a URL-safe base64 string.
    
    Args:
        data (dict) -> json dict format: The data to encode.

    Returns:
        str: A URL-safe base64-encoded string.
    """
    json_data = json.dumps({
        "type": "JWT",
        "alg": "HS256",
    })
    # kegunaan json.dumps() untuk mengubah data menjadi string JSON
    # dan harus mengubah ("+") menjadi ("-"), ("/") menjadi ("_"), dan ("=") dibuang untuk membuatnya URL-safe
    return base64.urlsafe_b64encode(json_data.encode()).rstrip(b'=').decode()

def base64_urlsafe_decode(data: str):
    """
    Decodes a URL-safe base64 string back into a dictionary.
    
    Args:
        data (str): A URL-safe base64-encoded string.

    Returns:
        dict: The decoded dictionary.
    """
    json_data = base64.urlsafe_b64decode(data + '==').decode()
    return json.loads(json_data)