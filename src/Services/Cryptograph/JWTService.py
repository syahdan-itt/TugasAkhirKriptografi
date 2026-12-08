from src.Services.JSONService import *
import hmac
from dotenv import load_dotenv
import os

load_dotenv()

default_header = {
    "typ": "JWT",
    "alg": "HS256"
}

def generate_signature(header: dict, payload: dict):
    """
    generate_signature generates a signature for the given header and payload using the provided secret key.
    
    Args:
        header (dict): The header of the JWT.
        payload (dict): The payload of the JWT.
        secret (str): The secret key used for signing.
        
    Returns:
        str: The generated signature as a URL-safe base64-encoded string.
    """
    
    secret: str = os.getenv("JWT_SECRET")
    
    # Convert the header and payload to JSON strings
    header_json = base64_urlsafe_encode(header)
    payload_json = base64_urlsafe_encode(payload)
    
    # Concatenate the header and payload with a dot
    structured_data = f"{header_json}.{payload_json}"
    
    # Generate the signature using HMAC with SHA-256
    signature = hmac.new(secret, structured_data, "sha-256").digest()
    encoded_signature = base64_urlsafe_encode(signature)
    
    token = f"{header_json}.{payload_json}.{encoded_signature}"
    
    return token


def verify_token(token: str):
    secret = os.getenv("JWT_SECRET")
    
    # Split the token into its components
    try:
        header_b64, payload_b64, signature_b64 = token.split(".")
    except ValueError:
        raise ValueError("Invalid token format. Token must have three parts separated by dots.")
    
    