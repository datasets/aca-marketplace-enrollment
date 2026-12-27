Sign-ups for health insurance through the Affordable Care Act marketplaces doubled in five years, from 11.4 million for 2020 to a record 24.3 million for 2025, then fell to 23.1 million for 2026. In the same year the average monthly premium people paid after subsidies rose from $113 to $178. This dataset gives sign-ups during open enrollment in every state and DC for each plan year from 2017 to 2026, with new and returning consumers, the number receiving subsidies, and average premiums before and after subsidies, from the Centers for Medicare & Medicaid Services.

## What stands out

- **The South drove the boom.** Texas went from 1.1 million sign-ups for 2020 to 4.2 million for 2026, and Louisiana and Mississippi more than tripled, with Georgia and Alabama close behind. Florida, with 4.5 million, has one in five of all sign-ups; Florida, Texas and Georgia together have 43%.
- **2026 brought the first fall since 2020.** Sign-ups dropped most in North Carolina (22%), Ohio (20%), West Virginia and Indiana (17%), and Arizona and Delaware (16%).
- **Most people get a subsidy**: 87% of 2026 sign-ups had an advance premium tax credit. The average premium after subsidies was $111 a month for 2024 and $113 for 2025, then rose to $178 for 2026.
- **New customers have slowed**: 3.6 million new consumers for 2026, against 5.2 million for 2024.

## Data

- `data/national.csv`: one row per plan year, 2017 to 2026: total sign-ups (plan selections), new and returning consumers, consumers with subsidies, and how many states used HealthCare.gov.
- `data/state-enrollment.csv`: one row per state and plan year (510 rows), with platform (whether the state used the federal HealthCare.gov enrollment platform; some states run their own marketplace on it), sign-ups, new and returning consumers, consumers with subsidies and average monthly premiums before and after subsidies.

Sign-ups are plan selections made, or automatic re-enrollments, during each year's open enrollment period (from 1 November of the year before; end dates vary by state); they are not the number of people who paid and kept coverage, which is lower. Average premiums after subsidies in this README are national averages weighted by sign-ups, over states with figures: some state-run marketplaces did not report premiums in some years (California, DC, New York and Washington in 2017; Idaho in 2019-2021; Nevada in 2020-2022), so averages for those years are not fully comparable. A few source oddities are kept as published (Kentucky 2017 reports almost no returning consumers). 2015 and 2016 are left out because CMS's files for those years cover only HealthCare.gov states.

## Source and licence

Centers for Medicare & Medicaid Services, [Marketplace Open Enrollment Period Public Use Files](https://www.cms.gov/data-research/statistics-trends-and-reports/marketplace-products), state-level files for plan years 2017 to 2026 (kept in `archive/`). A work of the US federal government, in the public domain in the United States. Please credit CMS.

## Upkeep

Frozen snapshot, retrieved on 19 December 2026. CMS publishes each plan year's state-level file in the spring after open enrollment closes (2027's in early 2027); adding it means saving the file in `archive/` and extending the year range in `scripts/build.py` (`python3 scripts/build.py`, needs openpyxl).
