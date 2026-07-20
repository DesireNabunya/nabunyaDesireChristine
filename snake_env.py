"""
Snake game environment built for reinforcement learning.
Handles game rules, state representation, and rewards.

"""

import random
from collections import namedtuple
from enum import Enum

Point = namedtuple('Point', ['x', 'y'])


class Direction(Enum):
    RIGHT = 0
    DOWN = 1
    LEFT = 2
    UP = 3


# Grid settings
BLOCK_SIZE = 20
GRID_WIDTH = 20
GRID_HEIGHT = 20


class SnakeGame:
    def __init__(self):
        self.width = GRID_WIDTH
        self.height = GRID_HEIGHT
        self.reset()

    def reset(self):
        self.direction = Direction.RIGHT
        self.head = Point(self.width // 2, self.height // 2)
        self.snake = [
            self.head,
            Point(self.head.x - 1, self.head.y),
            Point(self.head.x - 2, self.head.y),
        ]
        self.score = 0
        self.food = None
        self._place_food()
        self.frame_iteration = 0

    def _place_food(self):
        while True:
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            candidate = Point(x, y)
            if candidate not in self.snake:
                self.food = candidate
                break

    def is_collision(self, point=None):
        if point is None:
            point = self.head
        # Wall collision
        if point.x < 0 or point.x >= self.width or point.y < 0 or point.y >= self.height:
            return True
        # Self collision
        if point in self.snake[1:]:
            return True
        return False

    def step(self, action):
        """
        action: [1,0,0] = straight, [0,1,0] = right turn, [0,0,1] = left turn
        Returns: reward, game_over, score
        """
        self.frame_iteration += 1

        # Move
        self._move(action)
        self.snake.insert(0, self.head)

        reward = 0
        game_over = False

        # Timeout to stop the snake looping forever without eating
        if self.is_collision() or self.frame_iteration > 100 * len(self.snake):
            game_over = True
            reward = -10
            return reward, game_over, self.score

        # Eat food or move
        if self.head == self.food:
            self.score += 1
            reward = 10
            self._place_food()
        else:
            self.snake.pop()

        return reward, game_over, self.score

    def _move(self, action):
        clockwise = [Direction.RIGHT, Direction.DOWN, Direction.LEFT, Direction.UP]
        idx = clockwise.index(self.direction)

        if action == [1, 0, 0]:
            new_dir = clockwise[idx]  # straight, no change
        elif action == [0, 1, 0]:
            new_dir = clockwise[(idx + 1) % 4]  # right turn
        else:
            new_dir = clockwise[(idx - 1) % 4]  # left turn

        self.direction = new_dir

        x, y = self.head.x, self.head.y
        if self.direction == Direction.RIGHT:
            x += 1
        elif self.direction == Direction.LEFT:
            x -= 1
        elif self.direction == Direction.DOWN:
            y += 1
        elif self.direction == Direction.UP:
            y -= 1

        self.head = Point(x, y)