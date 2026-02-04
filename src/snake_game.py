"""
贪吃蛇游戏
使用 Python curses 库实现
"""

import curses
from curses import KEY_RIGHT, KEY_LEFT, KEY_UP, KEY_DOWN
from random import randint
import time


def main(stdscr):
    # 初始化屏幕
    curses.curs_set(0)  # 隐藏光标
    stdscr.nodelay(1)   # 非阻塞模式
    stdscr.timeout(100) # 刷新间隔
    
    # 获取屏幕尺寸
    sh, sw = stdscr.getmaxyx()
    
    # 创建游戏区域
    win = curses.newwin(sh, sw, 0, 0)
    win.keypad(1)
    win.border(0)
    win.nodelay(1)
    
    # 初始化蛇的位置（中心）
    snake = [
        [sh // 2, sw // 4],
        [sh // 2, sw // 4 - 1],
        [sh // 2, sw // 4 - 2]
    ]
    
    # 初始化食物位置
    food = [sh // 2, sw // 2]
    win.addch(food[0], food[1], '*')
    
    # 初始化方向
    key = KEY_RIGHT
    score = 0
    
    # 显示初始信息
    win.addstr(0, 2, f'Score: {score}')
    win.addstr(0, sw - 15, 'Press q to quit')
    
    while True:
        # 获取按键
        next_key = win.getch()
        
        # 处理暂停和退出
        if next_key == ord(' '):
            # 暂停功能
            win.addstr(0, sw // 2 - 5, 'PAUSED')
            win.refresh()
            while True:
                resume_key = win.getch()
                if resume_key == ord(' '):
                    win.addstr(0, sw // 2 - 5, '      ')  # 清除暂停文字
                    break
                elif resume_key == ord('q'):
                    return
        elif next_key != -1:
            key = next_key
        
        # 检查是否退出
        if key == ord('q'):
            break
            
        # 计算蛇的新头部位置
        new_head = [snake[0][0], snake[0][1]]
        
        if key == KEY_DOWN:
            new_head[0] += 1
        elif key == KEY_UP:
            new_head[0] -= 1
        elif key == KEY_LEFT:
            new_head[1] -= 1
        elif key == KEY_RIGHT:
            new_head[1] += 1
            
        # 检查碰撞边界
        if (
            new_head[0] <= 0 or 
            new_head[0] >= sh - 1 or 
            new_head[1] <= 0 or 
            new_head[1] >= sw - 1
        ):
            break
            
        # 检查撞到自己
        if new_head in snake:
            break
            
        # 将新头部加入蛇身
        snake.insert(0, new_head)
        
        # 检查是否吃到食物
        if snake[0] == food:
            # 更新分数
            score += 1
            win.addstr(0, 2, f'Score: {score}')
            
            # 生成新食物
            while True:
                nf = [
                    randint(1, sh - 2),
                    randint(1, sw - 2)
                ]
                if nf not in snake:
                    food = nf
                    break
            win.addch(food[0], food[1], '*')
        else:
            # 移除蛇尾
            tail = snake.pop()
            win.addch(tail[0], tail[1], ' ')
        
        # 绘制蛇
        win.addch(snake[0][0], snake[0][1], '#')
    
    # 游戏结束
    win.clear()
    win.addstr(sh // 2, sw // 2 - 5, "GAME OVER")
    win.addstr(sh // 2 + 1, sw // 2 - 10, f"Final Score: {score}")
    win.addstr(sh // 2 + 2, sw // 2 - 15, "Press any key to exit")
    win.refresh()
    win.nodelay(0)
    win.getch()


if __name__ == "__main__":
    curses.wrapper(main)