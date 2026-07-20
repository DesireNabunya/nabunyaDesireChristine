"""
Trains the Q-learning agent to play Snake, with live pygame visualization.

Run with:  python train.py
Press ESC or close the window to stop early (progress is saved).
"""

import pygame
import sys
from snake_env import SnakeGame, BLOCK_SIZE, GRID_WIDTH, GRID_HEIGHT
from agent import QLearningAgent

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (200, 0, 0)
GRAY = (40, 40, 40)

# Window layout: game grid on the left, stats panel on the right
STATS_WIDTH = 220
WINDOW_WIDTH = GRID_WIDTH * BLOCK_SIZE + STATS_WIDTH
WINDOW_HEIGHT = GRID_HEIGHT * BLOCK_SIZE

SPEED = 60          # frames per second while training (higher = faster training)
MAX_GAMES = 300      # stop training after this many games


def draw(screen, font, game, agent, high_score, scores):
    screen.fill(BLACK)

    # Draw snake
    for i, point in enumerate(game.snake):
        color = DARK_GREEN if i == 0 else GREEN
        pygame.draw.rect(screen, color, pygame.Rect(point.x * BLOCK_SIZE, point.y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))

    # Draw food
    pygame.draw.rect(screen, RED, pygame.Rect(game.food.x * BLOCK_SIZE, game.food.y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))

    # Stats panel
    panel_x = GRID_WIDTH * BLOCK_SIZE
    pygame.draw.rect(screen, GRAY, pygame.Rect(panel_x, 0, STATS_WIDTH, WINDOW_HEIGHT))

    lines = [
        f"Game: {agent.n_games}",
        f"Score: {game.score}",
        f"High Score: {high_score}",
        f"Epsilon: {agent.epsilon:.3f}",
        f"Q-states seen: {len(agent.q_table)}",
        "",
        f"Last 10 avg:",
        f"{(sum(scores[-10:]) / len(scores[-10:])):.1f}" if scores else "0.0",
    ]
    for i, line in enumerate(lines):
        text = font.render(line, True, WHITE)
        screen.blit(text, (panel_x + 15, 20 + i * 28))

    pygame.display.flip()


def train():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Q-Learning Snake")
    font = pygame.font.SysFont('consolas', 18)
    clock = pygame.time.Clock()

    game = SnakeGame()
    agent = QLearningAgent()

    scores = []
    high_score = 0

    running = True
    while running and agent.n_games < MAX_GAMES:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        # 1. Observe current state
        state_old = agent.get_state(game)

        # 2. Choose an action (epsilon-greedy)
        action, action_idx = agent.choose_action(state_old)

        # 3. Take the action, observe reward + new state
        reward, done, score = game.step(action)
        state_new = agent.get_state(game)

        # 4. Update Q-table
        agent.update(state_old, action_idx, reward, state_new, done)

        # 5. Draw current frame
        draw(screen, font, game, agent, high_score, scores)
        clock.tick(SPEED)

        if done:
            scores.append(score)
            if score > high_score:
                high_score = score
            agent.n_games += 1
            agent.decay_epsilon()
            print(f"Game {agent.n_games:4d} | Score: {score:3d} | High Score: {high_score:3d} | Epsilon: {agent.epsilon:.3f}")
            game.reset()

    agent.save('q_table.pkl')
    print(f"\nTraining finished. Q-table saved to q_table.pkl ({len(agent.q_table)} states learned).")
    pygame.quit()


if __name__ == '__main__':
    train()