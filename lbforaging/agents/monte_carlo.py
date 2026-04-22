import logging
import math
import pickle
import random
import time

import plotly.graph_objs as go
import networkx as nx
from networkx.drawing.nx_pydot import graphviz_layout

from lbforaging.foraging.environment import ForagingEnv as Env
from lbforaging.agents.agent import BaseAgent


MCTS_DEPTH = 15

logger = logging.getLogger(__name__)


def plot_graph(G):
    pass


class Node:
    def __init__(self, state: Env):
        self.root = None

        self.move = None
        self.visits = 0
        self.reward = 0
        self.parent = None
        self.children = []

        self.state = state

        self.available_moves = set(state.get_valid_actions())
        self.tried_moves = set()

        self.is_terminal = False

    def not_expanded(self):
        pass

    def non_terminal(self):
        pass

    def expand(self):
        pass

    def add_child(self, move):
        pass

    def best_child(self, c=2, h=10):
        pass

    def most_visited_child(self):
        pass


class MonteCarloAgent(BaseAgent):
    name = "Monte Carlo Agent"

    def __init__(self, *kargs, **kwargs):
        super().__init__(*kargs, **kwargs)
        pass

    def step(self, obs):
        pass

    def uct_search(self, state: Env, timeout=0.5):
        pass

    def backup(self, u: Node, delta: float):
        pass

    def tree_policy(self, u: Node):
        pass

    def random_play(self, state: Env):
        pass

    def default_policy(self, u: Node):
        pass
