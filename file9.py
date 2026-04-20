import logging
import sys

def get_logger(name, level=logging.DEBUG):
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger
    logger.setLevel(level)
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter(
        "[%(asctime)s] %(levelname)-8s %(name)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    ))
    logger.addHandler(handler)
    return logger

if __name__ == "__main__":
    log = get_logger("file9")
    log.debug("debug 信息")
    log.info("info 信息")
    log.warning("warning 信息")
    log.error("error 信息")
