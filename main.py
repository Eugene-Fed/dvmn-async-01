import time
import curses
import asyncio
import random


TIC_TIMEOUT = 0.1  # TODO
STAR_VARIANTS = r'+', r'*', r'.', r':'
STAR_STEP = 8  # среднее расстояние между соседними звёздами


async def blink(canvas, row, column, symbol='*'):
    while True:
        canvas.addstr(row, column, symbol, curses.A_DIM)
        for _ in range(random.randint(3000, 6000)):
            await asyncio.sleep(0)

        canvas.addstr(row, column, symbol)
        for _ in range(random.randint(200, 400)):
            await asyncio.sleep(0)

        canvas.addstr(row, column, symbol, curses.A_BOLD)
        for _ in range(random.randint(400, 800)):
            await asyncio.sleep(0)

        canvas.addstr(row, column, symbol)
        for _ in range(random.randint(300, 500)):
            await asyncio.sleep(0)


def draw(canvas):
    curses.curs_set(False)
    # canvas.border()
    window_max_coords = canvas.getmaxyx()
    max_stars_in_col = window_max_coords[0] // STAR_STEP
    max_start_in_row = window_max_coords[1] // STAR_STEP

    coroutines = list()

    for i_frame in range(max_stars_in_col):
        for j_frame in range(max_start_in_row):
            i_position = i_frame * STAR_STEP + random.randint(1, STAR_STEP-1)
            j_position = j_frame * STAR_STEP + random.randint(1, STAR_STEP-1)
            coroutines.append(blink(canvas, i_position, j_position, random.choice(STAR_VARIANTS)))

    while True:
        for coroutine in coroutines.copy():
            try:
                coroutine.send(None)
                canvas.refresh()
            except StopIteration:
                corutunes.remove(coroutine)
        if not coroutines:
            break  


if __name__ == '__main__':
    curses.update_lines_cols()
    curses.wrapper(draw)
