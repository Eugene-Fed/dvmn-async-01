import asyncio
import curses
import random

from fire_animation import fire, Sprite
from curses_tools import Sleep as async_sleep
from curses_tools import draw_frame, read_controls
from itertools import cycle, islice


TIC_TIMEOUT = 0.1  # TODO
STAR_VARIANTS = r"+", r"*", r".", r":"
STAR_STEP = 5  # Average star to star distance


async def blink(canvas, row, column, symbol="*"):
    while True:
        canvas.addstr(row, column, symbol, curses.A_DIM)
        # await async_sleep(random.uniform(2.0, 5.0))
        for _ in range(random.randint(3000, 6000)):
            await asyncio.sleep(0)

        canvas.addstr(row, column, symbol)
        # await async_sleep(random.uniform(2.0, 4.0))
        for _ in range(random.randint(200, 400)):
            await asyncio.sleep(0)

        canvas.addstr(row, column, symbol, curses.A_BOLD)
        # await async_sleep(random.uniform(4.0, 8.0))
        for _ in range(random.randint(400, 800)):
            await asyncio.sleep(0)

        canvas.addstr(row, column, symbol)
        # await async_sleep(random.uniform(3.0, 5.0))
        for _ in range(random.randint(300, 500)):
            await asyncio.sleep(0)


async def add_animate(canvas, start_row, start_column, sprites):
    blank_sprite = ""
    for sprite in cycle(sprites):
        # draw_frame(
        #     canvas, 
        #     start_row, 
        #     start_column, 
        #     sprite, 
        #     window_max_y,
        #     window_max_x,
        #     negative=True)

        for i in range(window_max_y):
            blank_spirte = blank_sprite + " " * window_max_x
        draw_frame(canvas, 0, 0, blank_sprite, window_max_y, window_max_x, negative=True)

        draw_frame(canvas, start_row, start_column, sprite)
        # await async_sleep(100)
        for _ in range(300):
            await asyncio.sleep(0)


def draw(canvas):
    curses.curs_set(False)
    # canvas.border()
    window_max_coords = canvas.getmaxyx()
    max_stars_in_col = window_max_coords[0] // STAR_STEP
    max_stars_in_row = window_max_coords[1] // STAR_STEP

    coroutines = []

    for i_frame in range(max_stars_in_col):
        for j_frame in range(max_stars_in_row):
            if random.choice((True, False)):  # Several frames can be blank
                i_position = i_frame * STAR_STEP + random.randint(1, STAR_STEP - 1)
                j_position = j_frame * STAR_STEP + random.randint(1, STAR_STEP - 1)
                coroutines.append(
                    blink(canvas, i_position, j_position, random.choice(STAR_VARIANTS))
                )

    coroutines.append(
        fire(canvas, window_max_coords[0] // 2, window_max_coords[1] // 2)
    )

    coroutines.append(
        add_animate(
            canvas, 
            window_max_coords[0] // 2, 
            window_max_coords[1] // 2,
            window_max_coords[0], 
            window_max_coords[1],
            Sprite().rocket_sprites

        )
    )

    while True:

        for coroutine in coroutines.copy():
            try:
                coroutine.send(None)
                canvas.refresh()
            except StopIteration:
                coroutines.remove(coroutine)
        if not coroutines:
            break


if __name__ == "__main__":
    curses.update_lines_cols()
    curses.wrapper(draw)
