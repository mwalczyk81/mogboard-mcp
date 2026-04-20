from dotenv import load_dotenv
import os

# Load .env file if it exists
load_dotenv()

DEFAULT_WORLD = os.getenv("DEFAULT_WORLD", "Hyperion")
DEFAULT_DC = os.getenv("DEFAULT_DC", "Primal")

PRIMAL_WORLDS = [
    "Behemoth",
    "Exodus",
    "Famfrit",
    "Hyperion",
    "Lamia",
    "Leviathan",
    "Ultros",
]
