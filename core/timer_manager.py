from PySide6.QtCore import QTime


class TimerManager:

    def __init__(self):
        self.elapsed_seconds = 0

    def reset(self):
        self.elapsed_seconds = 0

    def update(self):
        self.elapsed_seconds += 1

    def get_time(self):

        return QTime(
            0,
            0,
            0
        ).addSecs(
            self.elapsed_seconds
        ).toString("hh:mm:ss")