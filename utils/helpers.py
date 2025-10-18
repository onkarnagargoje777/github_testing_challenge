import time
from config import logger

def unique_name(prefix="test-repo"):
    name = f"{prefix}-{int(time.time())}"
    logger.info("Generated unique name: %s", name)
    return name
