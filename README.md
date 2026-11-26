[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/museuser15416081/makefun-news-image/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/museuser15416081/makefun-news-image/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

# News Image — make.fun Contest Entry

A newspaper front page summarizing the world news of Wednesday, 25 November 2026, built for the make.fun contest ("Sum up 25 November's world news in one image").

Contest page: [make.fun bounty — news-image-20261125](https://make.fun/bounty/news-image-20261125) · Join make.fun with my referral link: https://make.fun/r/mdw2e7jm

## The Front Page

Rendered as a traditional broadsheet front page for **THE WORLD TODAY**, featuring a lead story on global tariffs, alongside five grid stories covering international events from the day.

## Stories & Sources

1. **Lead Story (Global Economy):** US proposed new tariffs on 14 trading partners targeting excess industrial capacity, with the highest rates aimed at China.
   * *Sources:* Reuters; The Russell Record; BusinessWorld.
2. **Middle East:** Houthi forces struck a high-rise tower in Riyadh, Saudi Arabia (11 injured); second such attack within a week.
   * *Sources:* Reuters; Standard Topic.
3. **Technology & Courts:** Huawei convicted in a US federal criminal trial (guilty on 10 of 12 counts).
   * *Sources:* Reuters; The Russell Record.
4. **Space:** China's Shenzhou-24 docked with the Tiangong space station, carrying Pakistan's first astronaut, Muhammad Zeeshan Ali.
   * *Sources:* Reuters; Standard Topic; The Russell Record.
5. **Egypt:** Fuel tanker explosion and fire on Cairo's Ring Road (31 dead, 21 injured, 27 vehicles burned per Egyptian health ministry figures).
   * *Sources:* CNN; Reuters; Wikipedia; The Times.
6. **Markets:** Asian stocks fell on an AI shares sell-off, with Tokyo, Seoul, and Taipei closing down.
   * *Sources:* Standard Topic; AP.

Detailed notes and source lists are recorded in `NEWS-NOTES.md`.

## How the Image Was Made

The front page image (`entry.png`) is generated programmatically using Python and the Pillow library (`make_newspaper.py`). It uses professional typography (Noto Serif and Liberation Sans), a warm off-white broadsheet paper background (`#F7F4EE`), and clean newspaper column layouts, rules, and mastheads designed to remain readable even when scaled down to 300px.

## How to Run & Regenerate

* **Copy Entry to Output:**
  ```bash
  node main.ts
  ```
  Copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (defaults to `/output`), creating the directory if needed.
* **Regenerate Newspaper Image:**
  ```bash
  python3 make_newspaper.py
  ```

## Repository Files

* `NEWS-NOTES.md`: Factual summaries and source attributions for all six featured news stories.
* `make_newspaper.py`: Python script utilizing Pillow to draw the broadsheet front page and output `entry.png`.
* `entry.png`: The final generated 1024x1024 newspaper front page image.
* `main.ts`: Node 22 entry script that copies `entry.png` byte-for-byte to the target output directory.
* `README.md`: Project documentation and contest entry overview.
