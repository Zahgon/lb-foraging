import random

import numpy as np

from lbforaging.agents.agent import BaseAgent
from foraging.environment import Action


class HeuristicAgent(BaseAgent):
    name = "Heuristic Agent"

    def _center_of_players(self, players):
        pass

    def _move_towards(self, target, allowed):
        pass

    def step(self, obs):
        raise NotImplementedError("Heuristic agent is implemented by H1-H4")


class H1(HeuristicAgent):
    """
    H1 agent always goes to the closest food
    """

    name = "H1"

    def step(self, obs):
        pass


class H2(HeuristicAgent):
    """
    H2 Agent goes to the one visible food which is closest to the centre of visible players
    """

    name = "H2"

    def step(self, obs):
        pass


class H3(HeuristicAgent):
    """
    H3 Agent always goes to the closest food with compatible level
    """

    name = "H3"

    def step(self, obs):
        pass


class H4(HeuristicAgent):
    """
    H4 Agent goes to the one visible food which is closest to all visible players
     such that the sum of their and H4's level is sufficient to load the food
    """

    name = "H4"

    def step(self, obs):
        pass
