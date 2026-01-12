import threading
from typing import Dict, Optional

class BankState:
    _instance: Optional['BankState'] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance.accounts: Dict = {} # type: ignore
                    cls._instance._commission_percent: float = 2.0 # type: ignore
        return cls._instance

    @property
    def commission_percent(self) -> float:
        return self._commission_percent

    @commission_percent.setter
    def commission_percent(self, value: float):
        if value < 0:
            raise ValueError("Комісія не може бути від'ємною!")
        self._commission_percent = value

    def apply_commission(self, amount: float) -> float:
        return amount * (1 - self.commission_percent / 100)