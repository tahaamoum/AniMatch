# AniMatch

A desktop app that recommends anime based on what you've watched or the genres you like. Built with Python and Tkinter.

![AniMatch home screen](screenshot.png)

## Features

- **Find similar to what I've watched:** enter anime you've seen and get others that share the most genres with them
- **Find anime by favorite genres:** pick from 10 genres and see the best overlaps first
- **Cover art:** loaded live from the [Jikan API](https://jikan.moe/)
- Works without internet too, just without the covers

## Run it

You need Python 3.

```bash
git clone https://github.com/tahaamoum/AniMatch.git
cd AniMatch
pip install -r requirements.txt
python AniMatch.py
```

On Linux, you may also need Tkinter: `sudo apt install python3-tk`

## How it works

1. `animes.txt` lists anime by genre. The app reads it into a dictionary of genres, with a built-in copy as a backup.
2. For each anime you enter, AniMatch finds its genres and collects the other anime in them.
3. Results are sorted so the ones sharing the most genres come first.
4. Covers are saved in memory after the first download, so going back to one is instant.

## Built with

Python, Tkinter, requests, Pillow, Jikan REST API

## Author

Taha Amoum, Software Engineering student at the University of Ottawa
