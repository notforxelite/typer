import time
import curses

sentence = "the quick brown fox jumps over the lazy dog"

def main(stdscr):
    curses.start_color()
    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)
    stdscr.timeout(100)

    typed = ""
    start = 0
    while True:
        seconds = 0
        if start:
            seconds = time.time() - start

        stdscr.clear()
        stdscr.addstr(1, 2, "type this:")
        stdscr.addstr(3, 2, sentence)
        correct = 0
        for i in range(len(typed)):
            if typed[i] == sentence[i]:
                color = curses.color_pair(1)
                correct = correct +1
            else:
                color = curses.color_pair(2) | curses.A_UNDERLINE
            stdscr.addstr(3, 2 + i, sentence[i], color)

        wpm = 0
        accuracy = 0
        if seconds > 1:
            wpm = (len(typed) / 5) / (seconds / 60)
        if typed:
            accuracy = correct / len(typed) * 100
        stdscr.addstr(7, 2, f"WPM: {wpm:.0f}")
        stdscr.addstr(8, 2, f"Accuracy: {accuracy:.0f}%")
        stdscr.addstr(9, 2, f"Time: {seconds:.1f}s")

        if len(typed) == len(sentence):
            break
        stdscr.move(3, 2 + len(typed))
        try:
            key = stdscr.getkey()
        except curses.error:
            continue
        if start == 0:
            start = time.time()
        if key in ("KEY_BACKSPACE", "\x7f", "\b"):
            typed = typed[:-1]
        elif len(key) == 1:
            typed = typed + key

    stdscr.timeout(-1)
    stdscr.addstr(5, 2, "Done, press any key")
    stdscr.getkey()

curses.wrapper(main)
