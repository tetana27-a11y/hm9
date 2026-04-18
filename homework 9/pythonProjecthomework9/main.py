import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO)

today = datetime.now().strftime("%Y-%m-%d")

logging.info(f"Поточна дата: {today}")