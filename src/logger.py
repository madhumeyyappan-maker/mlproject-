import logging
import os
from datetime import datetime

# 1. Log file name
LOG_FILE = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"

# 2. Logs directory
logs_dir = os.path.join(os.getcwd(), "logs")
os.makedirs(logs_dir, exist_ok=True)

# 3. Full path for the log file
LOG_FILE_PATH = os.path.join(logs_dir, LOG_FILE)

# 4. Configure logging (force=True ensures new config)
logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="[ %(asctime)s ] %(lineno)d %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
    force=True
)

# 5. Test logging
logging.info("Logger is ready!")
logging.shutdown()  # flush to file

print(f"Log file created at: {LOG_FILE_PATH}")