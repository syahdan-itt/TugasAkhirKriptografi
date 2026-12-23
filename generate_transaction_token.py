from src.Services.Cryptograph.JWTService import create_transaction_token


if __name__ == "__main__":
    print(create_transaction_token("rekening-demo", 10_000))
