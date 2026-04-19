import logging
from datetime import datetime
import os

from logging.handlers import RotatingFileHandler
from colorlog import ColoredFormatter

file_handler: RotatingFileHandler

def setup_logging(name: str, log_dir):
     global file_handler

     if not os.path.exists(log_dir):
        os.makedirs(log_dir)
     latest_log = os.path.join(log_dir, 'latest.log')
     if os.path.exists(latest_log):
        current_time = datetime.now().strftime("%Y-%m-%d_%H-%S")
        old_log = os.path.join(log_dir, f"{current_time}.log")
        os.rename(latest_log, old_log)
     log_file = latest_log
     logger = logging.getLogger(name)
     logger.setLevel(logging.INFO)
     file_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
     file_handler = RotatingFileHandler(log_file, maxBytes=10 * 1024 * 1024, backupCount=5)
     file_handler.setFormatter(file_formatter)
     console_formatter = ColoredFormatter(
        '%(light_black)s%(asctime)s '
        '%(light_blue)s%(levelname)s '
        '%(purple)s%(name)-5s '
        '%(light_black)s| '
        '%(white)s%(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        reset=True,
        style='%'
     )
     console_handler = logging.StreamHandler()
     console_handler.setFormatter(console_formatter)
     logger.addHandler(file_handler)
     logger.addHandler(console_handler)
     return logger