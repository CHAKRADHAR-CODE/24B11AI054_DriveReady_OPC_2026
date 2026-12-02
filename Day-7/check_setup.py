"""Check RentVerse configuration without displaying secret values."""
import os
from pathlib import Path

def main():
    print("RentVerse Day 7 configuration")
    for key,desc in {"GROQ_API_KEY":"AI model access","MONGODB_URI":"MongoDB database"}.items():
        print(("OK" if os.getenv(key) else "MISSING")+f" - {key}: {desc}")
    for key,desc in {"OWNER_EMAIL":"Owner booking notification recipient","SMTP_HOST":"Email server","SMTP_USER":"Email account","SMTP_PASSWORD":"Email credential"}.items():
        print(("SET" if os.getenv(key) else "OPTIONAL")+f" - {key}: {desc}")
    print(".env file found" if Path(".env").exists() else "Create .env using .env.example")
    print("Secret values are never printed.")
if __name__=="__main__": main()
