# Decisions in a crisis

[Search the library](https://mjpuma.github.io/crisis-decision-research/) · [Download the catalog](catalog.csv) · [Nuclear evacuation research](https://github.com/mjpuma/nuclear-evacuation)

An annotated reading list for human mobility, cognition and nuclear evacuation. Records include studies, reviews, reports, public datasets and other primary sources. Coverage reflects two narrative reviews. Multiple records may refer to one population. Guide labels and incomplete citations should be checked against the original source.

## Maintaining the library

Edit catalog.csv as UTF-8, preserving existing IDs. Use a new unique ID for each addition. Keep original links and distinguish publication titles from guide labels. Run `python3 build.py` and commit the CSV and generated data.js together. Open index.html locally or run `node test.cjs` with Playwright and Chrome available to check search, filters and layout. A URL argument tests a deployed copy.

GitHub Pages serves the root of main. The original FLEE fork hosted the first two releases. This repository is the canonical catalog.
