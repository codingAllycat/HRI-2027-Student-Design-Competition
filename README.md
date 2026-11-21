# Mockingbird: A Robot Turning Subway Non-Places into Places

[한국어 README](README_korean.md)

Submission to the **HRI 2027 Student Design Competition** (theme: *Robots in Public Spaces*).
Submitted 2026-11-21. Results are announced 2026-12-18.

![Mockingbird robot and miniature platform](figures/teaser_with_drawings.jpg)

## Concept

A subway platform is a *non-place*: people pass through it, wait, and leave, and nothing there belongs to them.
Mockingbird is a mobile robot for the Jay St–MetroTech R platform in Brooklyn, New York.
It approaches waiting riders, shows them drawings made by other riders, and invites them to draw something of their own while they wait.
Each drawing becomes a tile in a photo mosaic shown on the wall across the tracks, so the riders themselves decorate the station and turn it into a place.

Design goals:

- **G1. Place-making.** Riders take part in designing the platform and give it identity, relations and history, so that even people who do not draw feel it as a place.
- **G2. Waiting.** Anyone can take part during a short or long wait, and the wait feels less boring.

## What is in this repository

| Folder | Contents |
|---|---|
| [`paper/`](paper/) | Submitted paper (PDF, 4 pages, ACM `acmart` sigconf) |
| [`figures/`](figures/) | Robot, miniature platform, drawing UI screens |
| [`station-selection/`](station-selection/) | How the station was chosen: MTA GTFS headway analysis scripts and results |
| [`platform-plan/`](platform-plan/) | Field-measured top-down plan of the Jay St R platform: layout data and drawing code |

### Station selection (`station-selection/`)

Criteria: a long train interval (so riders have time to take part) and many riders.

1. `1_compute_route_headways.py` reads the MTA GTFS feed (`stops.txt`, `trips.txt`, `stop_times.txt`) and computes the average headway per platform, direction and route for each time window (weekday 7–9, 11–15, 20–22, night 1–5, Sat/Sun 11–15).
2. `2_combine_platform_headways.py` combines all routes at a platform.
3. `3_borough_grouping.py` groups platforms by borough.

Result: 57 platforms (Staten Island Railway excluded) have at least 8 min on weekday middays and 12 min on Saturdays in both directions. Among them, **Jay St–MetroTech (R)** has the most riders (about 8.25 million in 2024).

The raw GTFS feed is not included. Download it from MTA: <https://rrgtfsfeeds.s3.amazonaws.com/gtfs_subway.zip> (feed version `20261028-fall-2026-pick`, valid 2026-11-01 to 2027-05-15) and unzip it into `x/` next to the scripts.
Data sources are listed in [`DATA_SOURCES_korean.md`](station-selection/DATA_SOURCES_korean.md).

### Platform plan (`platform-plan/`)

The platform was measured on site using floor tiles as the unit (1 unit = 4 tiles = 1,120 mm), and sketched by hand.
`platform_data.py` holds the measured layout (columns, stairs, escalators, benches, bins, tactile strip). `draw_platform.py` draws it as SVG/PNG:

```
python platform-plan/draw_platform.py output_name
```

The green areas are where the robot may move. The orange star marks the widest one (80.64 m × 2.24 m), used as the robot's safe region.

| Part 1 | Part 2 |
|---|---|
| ![part 1](platform-plan/jay_st_r_platform_final_part1.png) | ![part 2](platform-plan/jay_st_r_platform_final_part2.png) |

## Team and roles

Three undergraduate students from three different universities, with no advisor or lab support.

- **Taeheon Lee** (Korea University, Civil, Environmental and Architectural Engineering + Electrical Engineering; exchange student at NYU): concept and its two major revisions, writing the whole paper, station selection criteria and data sources, on-site platform measurement, turning the mock-demo feedback into needs (W1–W7) and robot requirements (N1–N14), design goals and evaluation plan, demo plan, final LaTeX assembly and submission.
- **Bosung Kim** (Seoul National University) and **Jimin Bella Kwon** (Kyungpook National University): robot demo hardware and software (Arduino UNO R4 WiFi, phone as screen and main controller, person detection on the miniature platform) and the demo video.
  <!-- TODO: say which teammate did which part, after checking with them. -->

## Use of generative AI

As stated in the paper, generative AI was used to write the GTFS headway calculation code, to draw the platform plan from the hand sketch and measurements, and to arrange the drawing figures. The criteria, data sources, measurements and every layout correction were decided by the team. AI was also used for translation and editing of the text.

## TODO

- [ ] Add the demo video link.
- [ ] Add the robot and drawing UI code **only after the teammates who wrote it agree**.
- [ ] `figures/mock_demo_drawings_grid.png` (12 mock-demo drawings): participants agreed to publication in the paper. Check that this covers GitHub before making the repository public.
- [ ] After the camera-ready version (2027-01-02), check the ACM rights form before replacing the PDF.

## Citation

```
Taeheon Lee, Bosung Kim, and Jimin Bella Kwon. 2027. Mockingbird: A Robot Turning Subway Non-Places into Places.
HRI 2027 Student Design Competition (submitted).
```
