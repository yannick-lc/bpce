"""
Load env variables and run main function.
"""

from dotenv import load_dotenv

from src.main import main

if __name__ == "__main__":
    load_dotenv()
    main()
