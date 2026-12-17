# Data

`raw/bike_sharing.csv` holds one row per hour from 1 October 2024 to 30 September 2026 (17,520 rows, 13 columns). It joins three sources:

| Source | Columns | License |
|---|---|---|
| [Capital Bikeshare trip records](https://capitalbikeshare.com/system-data), counted by the hour each trip started | `casual`, `member`, `rentals` | [Capital Bikeshare Data License Agreement](https://capitalbikeshare.com/data-license-agreement) |
| [Open-Meteo historical weather API](https://open-meteo.com/en/docs/historical-weather-api), central Washington, D.C. | `temperature`, `feels_like`, `humidity`, `precipitation`, `snowfall`, `wind_speed`, `cloud_cover`, `weather_code` | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Public holidays of Washington, D.C. | `holiday` | public information |

## Columns

| Column | Description |
|---|---|
| `datetime` | start of the hour, local time in Washington, D.C. |
| `casual` | rentals by casual riders (pay per ride or per day) |
| `member` | rentals by members (annual or monthly pass) |
| `rentals` | total rentals in the hour, **the prediction target** (`casual + member`) |
| `temperature` | air temperature in °C |
| `feels_like` | apparent temperature in °C |
| `humidity` | relative humidity in % |
| `precipitation` | rain and snow in the hour, in mm of water |
| `snowfall` | snowfall in the hour, in cm |
| `wind_speed` | wind speed in km/h |
| `cloud_cover` | share of the sky covered by clouds, in % |
| `weather_code` | WMO weather code (0 clear, 1–3 cloudy, 51–55 drizzle, 61–65 rain, 71–75 snow) |
| `holiday` | name of the public holiday, empty on all other days |

## Known quirks

- **Daylight saving time.** The table is a regular 24-hour grid. The spring-forward hour (02:00 on the second Sunday of March) exists but has 0 rentals; `prepare()` drops it. The autumn hour that happens twice (01:00 in early November) is stored as one row with both hours added together.
- `casual` and `member` add up to `rentals` in every row, so they leak the target and are never used as features.
