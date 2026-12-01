# Connections Helper

So you don't need pen and paper to keep track.

A single-page tool that fetches today's [NYT Connections](https://www.nytimes.com/games/connections) words and displays them in a draggable 4x4 grid. Rearrange the tiles to group them however you like — no sign-up, no install, no dependencies.

## Usage

Open `index.html` in a browser, or serve it locally:

```
python3 -m http.server 8000
```

The page will attempt to fetch today's puzzle automatically, trying several
sources in parallel and using whichever succeeds first:

1. This repo's own `puzzles/` folder, which a scheduled GitHub Action
   (`.github/workflows/fetch-puzzles.yml`) fills with NYT puzzles up to two
   weeks ahead
2. CORS proxies in front of the NYT API (allorigins and its hexlet mirror,
   corsproxy.io)
3. The NYT Connections API directly (works where CORS isn't enforced)
4. A [daily-updated community archive](https://github.com/Eyefyre/NYT-Connections-Answers)
   on GitHub (CORS-friendly; words are shuffled client-side so the solution
   groupings don't spoil the puzzle)

If every source fails, a Try Again button appears, along with manual-paste and
bookmarklet fallbacks.
