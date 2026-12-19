import time
import curses


def draw(canvas):
    # canvas.addstr(row, column, 'PRESS START', curses.A_REVERSE | curses.A_BOLD)
    curses.curs_set(False)
    canvas.border()
    while True:
        row, column = (5, 20)
        char = canvas.getch()
        key = canvas.getkey()
        print(f"Вы ввели  символ {char}, ключ {key}")
        canvas.refresh()
    time.sleep(5)
  
if __name__ == '__main__':
    curses.update_lines_cols()
    curses.wrapper(draw)