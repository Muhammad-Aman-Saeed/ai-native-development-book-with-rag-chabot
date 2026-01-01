import os
import sys
from dotenv import load_dotenv

print("Starting fresh environment test...")

# Clear any previously loaded environment variables related to database
if 'NEON_DATABASE_URL' in os.environ:
    del os.environ['NEON_DATABASE_URL']

print("Cleared NEON_DATABASE_URL from environment if it existed")

# Load environment variables from .env file
dotenv_path = os.path.join(os.path.dirname(__file__), '..', '..', '.env')
print(f"Trying to load .env file from: {dotenv_path}")

# Check if the file exists
if os.path.exists(dotenv_path):
    print(".env file exists, loading...")
    load_dotenv(dotenv_path)
    print(".env file loaded")
else:
    print(f".env file does not exist at: {dotenv_path}")
    # Try absolute path
    abs_path = "D:\\governorit\\quarter 4\\prompt_enineering\\hackathon_1\\.env"
    print(f"Trying absolute path: {abs_path}")
    if os.path.exists(abs_path):
        load_dotenv(abs_path)
        print("Loaded from absolute path")
    else:
        print("Absolute path also doesn't exist!")

# Check the database URL
db_url = os.getenv("NEON_DATABASE_URL")
print(f"NEON_DATABASE_URL after loading: '{db_url}'")

if db_url:
    print(f"Length: {len(db_url)}")
    print(f"First 10 chars: '{db_url[:10]}'")
    
    # Check if it starts with 'psql '
    if db_url.startswith('psql '):
        print("ERROR: Database URL still has 'psql ' prefix!")
        sys.exit(1)
    elif 'psql ' in db_url:
        print("ERROR: Database URL still contains 'psql ' somewhere!")
        sys.exit(1)
    else:
        print("OK: Database URL does not have 'psql ' prefix")
else:
    print("ERROR: NEON_DATABASE_URL is not set!")
    sys.exit(1)