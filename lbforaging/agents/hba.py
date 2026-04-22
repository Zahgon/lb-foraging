from collections import defaultdict
from functools import reduce
from itertools import product
import operator
import random

import numpy as np

from lbforaging.agents.q_agent import QAgent
from lbforaging.agents.heuristic_agent import H1, H2, H3, H4
from lbforaging.foraging.environment import ForagingEnv as Env


class HBAAgent(QAgent):
    name = "HBA"

    def __init__(self, *kargs, **kwargs):
        super().__init__(*kargs, **kwargs)

        self.type_space = [H1, H2, H3, H4]

        N = 2  # todo N is number of agents
        D = len(self.type_space)

        self.prev_likelihood = []
        self.belief = np.ones((N, D)) / D
        self.prev_obs = None

    def gtw(self, a, b, c):
        pass

    def choose_action(self, state, obs):
        pass

    def step(self, obs):
        pass

    def generate_typespace_moves(self, env, exclude_player=None):
        pass

    def update_belief(self, obs):
        pass

    def expand(self, obs, depth):
        pass
