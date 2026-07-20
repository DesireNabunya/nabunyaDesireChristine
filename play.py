"""
Loads the trained Q-table and watches the agent play Snake using
only what it has learned (epsilon = 0, no random exploration).

Run with:  python play.py
Press ESC or close the window to stop.
"""

import pygame
from snake_env import SnakeGame, BLOCK_SIZE, GRID_WIDTH, GRID_HEIGHT
from agent import QLearningAgent

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (200, 0, 0)
GRAY = (40, 40, 40)

STATS_WIDTH = 220
WINDOW_WIDTH = GRID_WIDTH * BLOCK_SIZE + STATS_WIDTH
WINDOW_HEIGHT = GRID_HEIGHT * BLOCK_SIZE

SPEED = 12  # slower than training so it's easy to watch
Q_TABLE_PATH = 'q_table.pkl'


def draw(screen, font, game, games_played, high_score, scores):
    screen.fill(BLACK)

    for i, point in enumerate(game.snake):
        color = DARK_GREEN if i == 0 else GREEN
        pygame.draw.rect(screen, color, pygame.Rect(point.x * BLOCK_SIZE, point.y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))

    pygame.draw.rect(screen, RED, pygame.Rect(game.food.x * BLOCK_SIZE, game.food.y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))

    panel_x = GRID_WIDTH * BLOCK_SIZE
    pygame.draw.rect(screen, GRAY, pygame.Rect(panel_x, 0, STATS_WIDTH, WINDOW_HEIGHT))

    avg = sum(scores) / len(scores) if scores else 0
    lines = [
        "TRAINED AGENT",
        "(no exploration)",
        "",
        f"Games played: {games_played}",
        f"Score: {game.score}",
        f"High Score: {high_score}",
        f"Average: {avg:.1f}",
    ]
    for i, line in enumerate(lines):
        text = font.render(line, True, WHITE)
        screen.blit(text, (panel_x + 15, 20 + i * 28))

    pygame.display.flip()


def play():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Q-Learning Snake — Trained Agent")
    font = pygame.font.SysFont('consolas', 18)
    clock = pygame.time.Clock()

    game = SnakeGame()
    agent = QLearningAgent()

    try:
        agent.load(Q_TABLE_PATH)
        print(f"Loaded Q-table with {len(agent.q_table)} learned states.")
    except FileNotFoundError:
        print(f"Could not find '{Q_TABLE_PATH}'. Run train.py first to generate it.")
        pygame.quit()
        return

    # No exploration: always pick the best known action
    agent.epsilon = 0.0

    games_played = 0
    high_score = 0
    scores = []

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        state = agent.get_state(game)
        action, _ = agent.choose_action(state)
        reward, done, score = game.step(action)

        draw(screen, font, game, games_played, high_score, scores)
        clock.tick(SPEED)

        if done:
            games_played += 1
            scores.append(score)
            if score > high_score:
                high_score = score
            print(f"Game {games_played} | Score: {score} | High Score: {high_score}")
            game.reset()

    pygame.quit()


if __name__ == '__main__':
    play()