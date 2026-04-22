import logging

import numpy as np

_MAX_INT = 999999


class BaseAgent:
    name = "Prototype Agent"

    def __repr__(self):
        return self.name

    def __init__(self, player):
        self.logger = logging.getLogger(__name__)
        self.player = player

    def __getattr__(self, item):
        return getattr(self.player, item)

    def _step(self, obs):
        pass

    def step(self, obs):
        raise NotImplementedError("You must implement an agent")

    def _closest_food(self, obs, max_food_level=None, start=None):
        pass

    def _make_state(self, obs):
        pass

    def cleanup(self):
        pass
