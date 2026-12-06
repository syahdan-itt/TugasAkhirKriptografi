import src.Services.JSONService


def generate_signature(header: dict, payload: dict, secret: str = ): -> str:
    """
    generate_signature generates a signature for the given header and payload using the provided secret key.
    
    Args:
        header (dict): The header of the JWT.
        payload (dict): The payload of the JWT.
        secret (str): The secret key used for signing.
        
    Returns:
        str: The generated signature as a URL-safe base64-encoded string.
    """
    