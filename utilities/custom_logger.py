'''
Log entries we can generate in the testcase itself.
Log file creation and the format of the log file, we need to specify one place. For that, wew are creating the logger file.
'''

# import logging
#
# class LogGen:
#     @staticmethod
#     def log_generator():
#         logging.basicConfig(filename=".\\Logs\\automation.logs",
#                             format='%(asctime)s: %(levelname)s: %(message)s', datefmt='%m%d%Y %I:%M:%S %p') #from where and how do we get these values
#         logger = logging.getLogger()
#         logger.setLevel(logging.INFO)
#         return logger

'''
Important Note:
Python’s logging module does not create intermediate directories automatically.
If Logs folder doesn’t exist in your project root, the logger will fail silently — no file is created, and often no error is shown.
'''

import logging
import os

class LogGen:
    @staticmethod
    def log_generator():
        log_dir = os.path.join(os.getcwd(), "Logs")
        os.makedirs(log_dir, exist_ok=True)
        log_file = os.path.join(log_dir, "automation.logs")

        logger = logging.getLogger(__name__)  # safer than root logger

        if not logger.handlers:  # avoid duplicate handlers
            file_handler = logging.FileHandler(log_file, mode="a")
            formatter = logging.Formatter(
                "%(asctime)s: %(levelname)s: %(message)s",
                datefmt="%m%d%Y %I:%M:%S %p"
            )
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)
            logger.setLevel(logging.INFO)

        return logger
