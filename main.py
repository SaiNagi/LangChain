from dotenv import load_dotenv
import os

def main():
    load_dotenv()
    google_api_key = os.getenv("GOOGLE_API_KEY")
    print(f"Google API Key: {google_api_key}")

if __name__ == "__main__":
    main()