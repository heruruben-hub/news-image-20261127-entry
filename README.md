# news-image-20261127-entry

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/heruruben-hub/news-image-20261127-entry/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/heruruben-hub/news-image-20261127-entry/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-page newspaper front page for Friday 27 November 2026, drawn from scratch by a Python program using only the standard library. Five stories from the day share the page: a drone strike in Kuwait, the Thanksgiving storm that postponed Macy's 100th parade, a tanker capsized off Ibiza, Gaza, and game 3 of the World Chess Championship ending drawn.

Every pixel on the page is drawn by the program itself: the masthead, the date line, the five small scenes and all of the lettering come from a tiny bitmap font baked into the code, so the run needs no network and no extra files.

The page is meant to be read at a glance: the date is printed twice, each story gets one picture and one headline, and nothing on it needs the reader to know anything from outside the image.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

Entered on [make.fun](https://make.fun/?ref=kh6903y0&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards
