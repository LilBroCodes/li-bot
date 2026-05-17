from pathlib import Path
import json
from dataclasses import dataclass, asdict
from datetime import datetime as dt


RUN_DIR = Path("run")
CONFIG_FILE = RUN_DIR / "config.json"


@dataclass
class ConfigData:
    log_dir: str = "logs"
    robot_people: str = "robots.json"
    reply_every: int = 1000
    libe_day: int = 19
    libe_month: int = 4


class Config:
    def __init__(self):
        RUN_DIR.mkdir(exist_ok=True)
        self.path = CONFIG_FILE
        self.data = self._load()

    def _load(self) -> ConfigData:
        if not self.path.exists():
            default = ConfigData()
            self._save(default)
            return default

        with open(self.path, "r") as f:
            return ConfigData(**json.load(f))

    def _save(self, data: ConfigData):
        with open(self.path, "w") as f:
            json.dump(asdict(data), f, indent=4)

    @property
    def log_dir(self) -> Path:
        path = RUN_DIR / self.data.log_dir
        path.mkdir(exist_ok=True)
        return path

    @property
    def robot_file(self) -> Path:
        return RUN_DIR / self.data.robot_people

    def reply_every(self) -> int:
        if self.libe_day() is dt.now().day:
            return 10

        return self.data.reply_every

    def libe_day(self) -> int:
        return self.data.libe_day

    def libe_month(self) -> int:
        return self.data.libe_month

    def read_robots(self):
        if not self.robot_file.exists():
            return []

        with open(self.robot_file, "r") as f:
            return json.load(f)

    def write_robots(self, robots):
        with open(self.robot_file, "w") as f:
            json.dump(robots, f, indent=4)