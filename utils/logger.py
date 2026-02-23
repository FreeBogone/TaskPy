import logging
import os
import sys

def setup_logging(
    log_dir=None,
    log_file_name="taskpy.log",
    level=logging.INFO,
    redirect_stdout=False
):
    """
    Set up logging for the application.

    Args:
        log_dir (str): Directory where log files will be stored.
                       Defaults to <project_root>/logs
        log_file_name (str): Name of the log file.
        level (int): Logging level (e.g., logging.INFO, logging.DEBUG)
        redirect_stdout (bool): If True, redirect sys.stdout and sys.stderr
                                to the logger (may cause recursion if console
                                handler is enabled).
    Returns:
        logging.Logger: Configured logger instance.
    """
    # Determine project root and logs directory
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    if log_dir is None:
        log_dir = os.path.join(project_root, "logs")
    os.makedirs(log_dir, exist_ok=True)

    log_file_path = os.path.join(log_dir, log_file_name)

    # Create or get logger named "taskpy"
    logger = logging.getLogger("TaskPy")
    logger.setLevel(level)

    # Prevent adding handlers multiple times if setup_logging is called repeatedly
    if logger.hasHandlers():
        logger.handlers.clear()

    # File handler - logs to a file
    file_handler = logging.FileHandler(log_file_path, encoding="utf-8")
    file_formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    file_handler.setFormatter(file_formatter)
    logger.addHandler(file_handler)

    # Console handler - logs to stdout
    console_handler = logging.StreamHandler(sys.stdout)
    console_formatter = logging.Formatter("%(levelname)s: %(message)s")
    console_handler.setFormatter(console_formatter)

    # Only add console handler if NOT redirecting stdout/stderr
    logger.addHandler(console_handler)

    return logger

def get_logger():
    """
    Returns the taskpy logger instance.
    Useful if you want to get the logger without configuring it again.
    """
    return logging.getLogger("TaskPy")
