import logging
import sys
from datetime import datetime

def get_logger(name, level=logging.DEBUG, log_file=None):
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "[%(asctime)s] %(levelname)-8s %(name)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console = logging.StreamHandler(sys.stdout)
    console.setFormatter(formatter)
    logger.addHandler(console)

    if log_file:
        fh = logging.FileHandler(log_file, encoding="utf-8")
        fh.setFormatter(formatter)
        logger.addHandler(fh)

    return logger

class TimedLogger:
    def __init__(self, name):
        self.logger = get_logger(name)

    def start(self, task):
        self._start = datetime.now()
        self.logger.info(f"开始: {task}")

    def end(self, task):
        elapsed = (datetime.now() - self._start).total_seconds()
        self.logger.info(f"完成: {task} — 耗时 {elapsed:.3f}s")


if __name__ == "__main__":
    log = get_logger("demo")
    log.debug("调试信息")
    log.info("普通信息")
    log.warning("警告信息")
    log.error("错误信息")

    tl = TimedLogger("timer")
    tl.start("示例任务")
    tl.end("示例任务")
