import asyncio
import curses
from pathlib import Path

PATH_TO_SPRITES = Path(r'./sprites')
ROCKET_SPRITES_FILE_NAME_PATTERN = 'rocket_frame_*'


class Sprite():
    rocket_file_names = []
    rocket_sprites = []

    def __init__(self):
        self.rocket_file_names = \
            sorted(p for p in PATH_TO_SPRITES.rglob(ROCKET_SPRITES_FILE_NAME_PATTERN) if p.is_file())
        for file_name in self.rocket_file_names:
            # with open(file_name, 'r', encoding='utf-8') as file:
            self.rocket_sprites.append(Path(file_name).read_text(encoding="utf-8"))


async def fire(canvas, start_row, start_column, rows_speed=-0.3, columns_speed=0):
    """Display animation of gun shot, direction and speed can be specified."""

    row, column = start_row, start_column

    canvas.addstr(round(row), round(column), "*")
    for _ in range(150):
        await asyncio.sleep(0)

    canvas.addstr(round(row), round(column), "O")
    for _ in range(150):
        await asyncio.sleep(0)
    canvas.addstr(round(row), round(column), " ")

    row += rows_speed
    column += columns_speed

    symbol = "-" if columns_speed else "|"

    rows, columns = canvas.getmaxyx()
    max_row, max_column = rows - 1, columns - 1

    curses.beep()

    while 0 < row < max_row and 0 < column < max_column:
        canvas.addstr(round(row), round(column), symbol)
        for _ in range(150):
            await asyncio.sleep(0)
        canvas.addstr(round(row), round(column), " ")
        row += rows_speed
        column += columns_speed


if __name__ == '__main__':
    sprite = Sprite()
    for s in sprite.rocket_sprites:
        for line in s.split(r'\n'):
            print(line)
        print()
