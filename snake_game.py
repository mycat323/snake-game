#!/usr/bin/env python3
"""
贪吃蛇游戏主入口
"""

from src.snake_game import main as game_main
import curses

if __name__ == "__main__":
    try:
        curses.wrapper(game_main)
    except KeyboardInterrupt:
        print("\nGame interrupted by user.")
    except Exception as e:
        print(f"An error occurred: {e}")