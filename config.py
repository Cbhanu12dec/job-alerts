import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from dotenv import load_dotenv

load_dotenv()
# Email config
EMAIL_FROM = os.getenv("FROM_EMAIL")
EMAIL_PASSWORD = os.getenv("APP_PASSWORD")
EMAIL_TO = [e.strip() for e in os.getenv("TO_EMAIL", "").split(",") if e.strip()]

# Twilio / WhatsApp config
TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_TOKEN = os.getenv("TWILIO_TOKEN")
WHATSAPP_FROM = os.getenv("WHATSAPP_FROM")  # e.g. "whatsapp:+14155238886"
WHATSAPP_TO = os.getenv("WHATSAPP_TO")      # e.g. "whatsapp:+1XXXXXXXXXX"

# Storage paths
SEEN_DIR = os.path.join(os.path.dirname(__file__), "seen")
os.makedirs(SEEN_DIR, exist_ok=True)

def get_seen_file(name: str) -> str:
    return os.path.join(SEEN_DIR, f"seen_{name}.txt")

def create_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("window-size=1920x1080")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )
    return driver
