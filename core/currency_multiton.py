import threading
from typing import Dict, Optional

class Currency:
    _instances: Dict[str, 'Currency'] = {}
    _lock: threading.Lock = threading.Lock()

    def __new__(cls, code: str, rate: float):
        with cls._lock:
            if code not in cls._instances:
                instance = super().__new__(cls)
                cls._instances[code] = instance
            return cls._instances[code]

    def __init__(self, code: str, rate: float):
        self.code = code
        self.rate = rate  

    @property
    def rate(self) -> float:
        return self._rate

    @rate.setter
    def rate(self, value: float):
        if value <= 0:
            raise ValueError("Курс валюти має бути більшим за 0!")
        self._rate = value

    def __repr__(self):
        return f"Currency(code='{self.code}', rate={self.rate})"