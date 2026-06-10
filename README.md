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

1. The NYT Connections API directly (works where CORS isn't enforced)
2. CORS proxies in front of the NYT API (allorigins, corsproxy.io)
3. A [daily-updated community archive](https://github.com/Eyefyre/NYT-Connections-Answers)
   on GitHub (CORS-friendly; words are shuffled client-side so the solution
   groupings don't spoil the puzzle)

If every source fails, a Try Again button appears, along with manual-paste and
bookmarklet fallbacks.
