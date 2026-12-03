# ELE 241 Final study guide

Study site for the ELE 241 final (MOSFET amplifiers, CMOS logic, CMOS inverter), by Hashim AlJamal.

- **Lessons**: 18 short lessons with slide and whiteboard figures
- **Practice**: 41 questions with step-by-step solutions; the figure highlights the parts used in each step (class examples, slides, HW5, ADS Assignment 4, two previous finals, plus two marked extras)
- **Summary** and **Cheat sheet** (with what is *not* on the equation sheet)
- Equation sheet drawer (press **E**), progress tracking, dark mode, works offline (installable)

Sources: lecture recordings 18–24 and their transcripts, Lecture 8 and 9 slides, HW5, ADS Assignment 4 and the previous final.

## Files
- `index.html`: the whole site in one file (KaTeX and images embedded)
- `sw.js`, `manifest.webmanifest`, icons: offline app support. Bump `VERSION` in `sw.js` after changing `index.html`.
- `src/`: sources. `draw.js` draws every circuit and graph (the originals stay in `src/img/` for the Original button on each figure). Step highlights are the `FS` table at the end of `questions.py`. Edit `questions.py` (practice) or `content.py` (lessons, summary, cheat sheet), then run `python3 src/build.py` to regenerate `index.html`.
