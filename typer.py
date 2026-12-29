import curses

sentence = "the quick brown fox jumps over the lazy dog"

def main(stdscr):
    curses.start_color()
    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)

    stdscr.clear()
    stdscr.addstr(1, 2, "Type this:")
    stdscr.addstr(3, 2, sentence)
    stdscr.refresh()

    typed = ""
    while len(typed) < len(sentence):
        stdscr.move(3, 2 + len(typed))
        key = stdscr.getkey()
        if key in ("KEY_BACKSPACE", "\x7f", "\b"):
            typed = typed[:-1]
        elif len(key) == 1:
            typed = typed + key
        stdscr.addstr(3, 2, sentence)
        for i in range(len(typed)):
            if typed[i] == sentence[i]:
                color = curses.color_pair(1)
            else:
                color = curses.color_pair(2) | curses.A_UNDERLINE
            stdscr.addstr(3, 2 + i, sentence[i], color)

    stdscr.addstr(5, 2, "Done, press any key")
    stdscr.getkey()

curses.wrapper(main)
