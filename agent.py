"""
Q-Learning agent for Snake.

State is represented as an 11-value tuple (danger straight/right/left,
current direction, food direction relative to head) — this keeps the
state space small enough for a table-based approach instead of a neural net.
"""

import random
import pickle
from collections import defaultdict
from snake_env import Direction, Point


class QLearningAgent:
    def __init__(self, lr=0.1, gamma=0.9, epsilon=1.0, epsilon_min=0.01, epsilon_decay=0.995):
        self.lr = lr                # learning rate
        self.gamma = gamma          # discount factor
        self.epsilon = epsilon      # exploration rate
        self.epsilon_min = epsilon_min
        self.epsilon_decay = epsilon_decay
        self.n_games = 0

        # Q-table: maps state (tuple) -> [Q_straight, Q_right, Q_left]
        self.q_table = defaultdict(lambda: [0.0, 0.0, 0.0])

    def get_state(self, game):
        head = game.head
        point_l = Point(head.x - 1, head.y)
        point_r = Point(head.x + 1, head.y)
        point_u = Point(head.x, head.y - 1)
        point_d = Point(head.x, head.y + 1)

        dir_l = game.direction == Direction.LEFT
        dir_r = game.direction == Direction.RIGHT
        dir_u = game.direction == Direction.UP
        dir_d = game.direction == Direction.DOWN

        state = (
            # Danger straight ahead
            (dir_r and game.is_collision(point_r)) or
            (dir_l and game.is_collision(point_l)) or
            (dir_u and game.is_collision(point_u)) or
            (dir_d and game.is_collision(point_d)),

            # Danger to the right (relative to current direction)
            (dir_u and game.is_collision(point_r)) or
            (dir_d and game.is_collision(point_l)) or
            (dir_l and game.is_collision(point_u)) or
            (dir_r and game.is_collision(point_d)),

            # Danger to the left
            (dir_d and game.is_collision(point_r)) or
            (dir_u and game.is_collision(point_l)) or
            (dir_r and game.is_collision(point_u)) or
            (dir_l and game.is_collision(point_d)),

            # Current direction
            dir_l, dir_r, dir_u, dir_d,

            # Food location relative to head
            game.food.x < head.x,  # food left
            game.food.x > head.x,  # food right
            game.food.y < head.y,  # food up
            game.food.y > head.y,  # food down
        )
        return tuple(int(v) for v in state)

    def choose_action(self, state):
        # Epsilon-greedy: explore randomly, or exploit best known action
        if random.random() < self.epsilon:
            move_idx = random.randint(0, 2)
        else:
            q_values = self.q_table[state]
            move_idx = q_values.index(max(q_values))

        action = [0, 0, 0]
        action[move_idx] = 1
        return action, move_idx

    def update(self, state, action_idx, reward, next_state, done):
        current_q = self.q_table[state][action_idx]

        if done:
            target = reward
        else:
            target = reward + self.gamma * max(self.q_table[next_state])

        # Q-learning update rule
        self.q_table[state][action_idx] += self.lr * (target - current_q)

    def decay_epsilon(self):
        if self.epsilon > self.epsilon_min:
            self.epsilon *= self.epsilon_decay

    def save(self, filepath='q_table.pkl'):
        with open(filepath, 'wb') as f:
            pickle.dump(dict(self.q_table), f)

    def load(self, filepath='q_table.pkl'):
        with open(filepath, 'rb') as f:
            loaded = pickle.load(f)
            self.q_table = defaultdict(lambda: [0.0, 0.0, 0.0], loaded)