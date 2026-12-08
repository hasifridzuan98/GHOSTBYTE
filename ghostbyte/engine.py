"""Bounded module dispatch for local defensive utilities."""
from .modules import MODULES

class Engine:
    def __init__(self):
        self._modules = dict(MODULES)

    def names(self):
        return tuple(sorted(self._modules))

    def execute(self, name, value):
        if name not in self._modules:
            raise ValueError("Unknown module")
        if not isinstance(value, str):
            raise TypeError("Input must be text")
        if len(value) > 65536:
            raise ValueError("Input too long")
        return self._modules[name](value)
