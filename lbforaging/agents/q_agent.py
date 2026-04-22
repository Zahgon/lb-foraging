import random
from itertools import repeat, product

import numpy as np
import pandas as pd

from lbforaging.agents import H1, BaseAgent
from lbforaging.foraging.environment import ForagingEnv as Env
from lbforaging.foraging.environment import Action


_CACHE = None


class QLearningTable:
    _DATA_FILE = "qtable.gz"

    def __init__(self, actions):
        self.actions = actions  # a list

        self.beta = 0.2
        self.gamma = 0.9  # reward decay
        self.lambda_ = 0.9
        self.e_min = 0.1

        self.lr_w = lambda t: 1 / (1000 + t / 10)
        self.lr_l = lambda t: 2 / (1000 + t / 10)

        self.q_table = pd.DataFrame(columns=self.actions, dtype=np.float64)
        self.e_table = pd.DataFrame(columns=self.actions, dtype=np.float64)

    def clear_table(self):
        pass

    def choose_action(self, observation):
        pass

    def learn(self, s, a, r, s_):
        pass

    # print("-------")

    def check_state_exist(self, state):
        pass


class QAgent(BaseAgent):
    name = "Q Agent"

    def __init__(self, *kargs, **kwargs):
        super().__init__(*kargs, **kwargs)

        self.Q = None
        self._prev_score = 0
        self._prev_state = None

        self.e_1 = 0
        self.e_2 = 0.2  # expand stage

    def expand(self, obs, depth):
        pass

    def choose_action(self, state, obs):
        pass

    def step(self, obs):
        pass
