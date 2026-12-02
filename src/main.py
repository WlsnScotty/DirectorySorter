# UNIX Automatic File Sorter

import poll
from time import sleep

from pathlib import Path

downloads = Path.home().joinpath("Downloads")

while True:
    sleep(10)
    poll.dir_poll(Path.home())
    poll.dir_poll(downloads)
