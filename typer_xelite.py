import curses
import time

sentence = "the quick brown fox jumps over the lazy dog"

logo = [
    "### # # #=# ### #=#",
    " #  ### #=# #-- #=#",
    " #   #  #   ### # \\",]

def center(stdscr, y, text, style=0):
    h, w = stdscr.getmaxyx()
    x = max(0, (w - len(text)) // 2)
    stdscr.addstr(y, x, text, style)
    return x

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

        stdscr.erase()
        h, w = stdscr.getmaxyx()
        top = max(0, (h - 9) // 2)

        for n in range(len(logo)):
            center(stdscr, top + n, logo[n], curses.A_BOLD)

        left = center(stdscr, top + 4, sentence, curses.A_DIM)
        correct = 0
        for i in range(len(typed)):
            if typed[i] == sentence[i]:
                color = curses.color_pair(1)
                correct = correct + 1
            else:
                color = curses.color_pair(2) | curses.A_UNDERLINE
            stdscr.addstr(top + 4, left + i, sentence[i], color)

        wpm = 0
        accuracy = 0
        if seconds > 1:
            wpm = (len(typed) / 5) / (seconds / 60)
        if typed:
            accuracy = correct / len(typed) * 100
        center(stdscr, top + 6, f"WPM: {wpm:.0f}   Accuracy: {accuracy:.0f}%   Time: {seconds:.1f}s")

        if len(typed) == len(sentence):
            break

        stdscr.move(top + 4, left + len(typed))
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
    center(stdscr, top + 8, "Done, press any key")
    stdscr.getkey()

def run():
    curses.wrapper(main)

if __name__ == "__main__":
    run()
