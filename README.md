# Connections Helper

So you don't need pen and paper to keep track.

A single-page tool that fetches today's [NYT Connections](https://www.nytimes.com/games/connections) words and displays them in a draggable 4x4 grid. Rearrange the tiles to group them however you like — no sign-up, no install, no dependencies.

## Usage

Visit the GitHub Pages site, or serve the repo locally:

```
python3 -m http.server 8000
```

The page loads today's puzzle from this repo's own `puzzles/` folder, which a
scheduled GitHub Action (`.github/workflows/fetch-puzzles.yml`) fills with NYT
puzzles up to two weeks ahead. Because the path is relative, the page must be
served over HTTP (e.g. GitHub Pages), not opened as a local file.

If the puzzle can't be loaded, a Try Again button appears, along with
manual-paste and bookmarklet fallbacks.
