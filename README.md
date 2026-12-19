Is crime in the United States going up or down? This dataset gives the violent and property crimes reported to the FBI every month since January 1985, with rates per 100,000 people and the share of the population the reporting police agencies cover, and yearly rates, from the FBI's Crime Data Explorer. It is updated monthly.

## What stands out

- **Violent crime is at its lowest since at least 1985.** The reported violent crime rate was 330 per 100,000 people in 2025, less than half its 1991 peak of 798, and down 9% from 2024 (363).
- **Property crime has fallen even further.** It was 1,552 per 100,000 in 2025, less than a third of 1991's 5,388.
- **The fall continued in 2026.** From January to August 2026 the violent crime rate was about 6% below the same months of 2025 and the property crime rate about 10% below, on provisional figures.
- **The 2020 rise was short.** Violent crime rose from 381 per 100,000 in 2019 to 399 in 2020 and 2022, then fell back.

## Data

- `data/annual.csv`: violent and property crime rates per 100,000 people for each completed year since 1985, with the number of offences reported and the average share of the population covered.
- `data/monthly.csv`: the same each month, with the US population and the population covered by agencies that reported.

Violent crime is murder, rape, robbery and aggravated assault; property crime is burglary, larceny-theft and motor vehicle theft. The latest months are incomplete.

## Method and caveats

These are crimes reported to the police and passed to the FBI, not all crimes: many go unreported, and the Bureau of Justice Statistics' victim survey gives a different picture. Not every police agency reports every month, so the rates here are per 100,000 people living in the areas of agencies that did report, and the yearly rate is the sum of the monthly rates; this is close to, but not the same as, the FBI's official national estimates. In 2021 the FBI switched to its new incident-based system (NIBRS) and many agencies, covering about a quarter of the population, did not report, so 2021 is less reliable. The latest months fill in as agencies report (coverage below 90% from mid-2026), and the FBI revises past data.

## Source and licence

FBI, [Crime Data Explorer](https://cde.ucr.cjis.gov/), summarized national data for violent and property crime, from its public API, retrieved 19 December 2026 and archived in `archive/`. A work of the US federal government, in the public domain in the United States (17 U.S.C. 105).

## Upkeep

Living, updated monthly. A GitHub Action (`.github/workflows/update.yml`) re-downloads the series on the 20th of each month (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
