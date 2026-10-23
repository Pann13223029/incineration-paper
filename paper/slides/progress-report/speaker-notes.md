# Progress Report: How to Present

The deck is `index.html` (31 slides: about 21 minutes of talk, then 2 backup answer slides and 8 resource slides with the thesis figures and tables). The full
spoken script, with timings, cues, and likely questions, is `script.html`.

## Start

From any terminal:

```bash
python3 -m http.server 8765 --bind 127.0.0.1 --directory /Users/pannphetra/paper
```

Then open two Chrome windows:

- Slides: http://localhost:8765/paper/slides/progress-report/
- Script: http://localhost:8765/paper/slides/progress-report/script.html

The script page follows the slides: whenever you change slide, it jumps to and
highlights that slide's lines. Use "Larger text" if you need it.

## In Zoom

1. Share screen, choose **the slides window only**, not the whole desktop, so
   the script stays private.
2. Click the slides window and press **F** for full screen.
3. Use → or Space for the next slide and ← for the previous one. You can also
   jump to a slide by adding `#N` to the address, e.g. `#10`.

Everything is local, so the deck works without internet. Stop the server with
Ctrl+C in its terminal afterwards.
