import curses

def main(stdscr):
    stdscr.clear()
    stdscr.addstr(1, 2, "TYPER")
    stdscr.addstr(3, 2, "Press any key to start")
    stdscr.refresh()
    stdscr.getkey()

curses.wrapper(main)
