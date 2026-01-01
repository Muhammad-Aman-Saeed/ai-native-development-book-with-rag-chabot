import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Check the database URL
db_url = os.getenv("NEON_DATABASE_URL")
print(f"NEON_DATABASE_URL: '{db_url}'")

# Test if it contains 'psql '
if db_url and db_url.startswith('psql '):
    print("ERROR: Database URL still has 'psql ' prefix!")
else:
    print("OK: Database URL does not have 'psql ' prefix")