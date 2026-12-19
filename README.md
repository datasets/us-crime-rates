Is crime in the United States going up or down? This dataset gives the violent and property crimes reported to the FBI every month since January 1985, with rates per 100,000 people and the share of the population the reporting police agencies cover, and yearly rates, from the FBI's Crime Data Explorer. It is updated monthly.

## What stands out

- **Violent crime is at its lowest since at least 1985.** The reported violent crime rate was 330 per 100,000 people in 2025 (the FBI's official national estimate is 328), less than half its 1991 peak of 798, and down 9% from 2024 (363).
- **Property crime has fallen even further.** It was 1,552 per 100,000 in 2025, less than a third of 1991's 5,388.
- **The fall seems to have continued in 2026.** From January to June 2026 the violent crime rate was about 5% below the same months of 2025 and the property crime rate about 9% below, on provisional figures that may yet narrow as late reports come in.
- **The 2020 rise has been reversed.** Violent crime rose from 381 per 100,000 in 2019 to 399 in 2020 and stayed near that level until 2023, then fell below its 2019 level from 2024.

## Data

- `data/annual.csv`: violent and property crime rates per 100,000 people for each completed year since 1985, with the number of offences reported and the average share of the population covered.
- `data/monthly.csv`: the same each month, with the US population and the population covered by agencies that reported.

Violent crime is murder, rape, robbery and aggravated assault; property crime is burglary, larceny-theft and motor vehicle theft. The latest months are incomplete and flagged as provisional.

## Method and caveats

These are crimes reported to the police and passed to the FBI, not all crimes: many go unreported, and the Bureau of Justice Statistics' victim survey gives a different picture. Not every police agency reports every month, so the rates here are per 100,000 people living in the areas of agencies that did report, and the yearly rate is the sum of the monthly rates; this is close to, but not the same as, the FBI's official national estimates. In 2021 the FBI switched to its new incident-based system (NIBRS) and many agencies, covering about a quarter of the population, did not report; the FBI calls its 2021 figures not comparable with other years, and the dip in 2021 is partly an artefact. The FBI widened its definition of rape in 2013, a small break in the violent series. The latest months fill in as agencies report (coverage below 90% from May 2026), so a year enters the yearly table only when every month is at least 70% covered, and the FBI revises past data. The series runs close to the FBI's official national estimates in recent years and up to about 5% above them in the early 1990s.

## Source and licence

FBI, [Crime Data Explorer](https://cde.ucr.cjis.gov/), summarized national data for violent and property crime, from its public API, retrieved 19 December 2026 and archived in `archive/`. A work of the US federal government, in the public domain in the United States (17 U.S.C. 105).

## Upkeep

Living, updated monthly. A GitHub Action (`.github/workflows/update.yml`) re-downloads the series on the 20th of each month (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
