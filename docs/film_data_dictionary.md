# Film Data Dictionary

| Variable | Description | Unit |
|---|---|---|
| scene_id | Unique scene identifier | Text |
| timestamp | Time within the film | HH:MM:SS |
| incarnation | Godzilla version | Text |
| beam_duration | Duration of atomic breath | Seconds |
| beam_width | Visible beam width | Pixels |
| beam_length | Visible beam length | Pixels |
| beam_area | Visible beam area | Pixels² |
| mean_red | Average red intensity | 0–255 |
| mean_green | Average green intensity | 0–255 |
| mean_blue | Average blue intensity | 0–255 |
| mean_brightness | Average image brightness | 0–255 |
| affected_screen_area | Proportion of frame affected visually | Percentage |
| destruction_type | Visually represented destruction | Category |
| source_timestamp | Time at which the observation was recorded | HH:MM:SS |
| measurement_confidence | Confidence in the measurement | Low / Medium / High |

## Measurement Rules

1. Use consistent video resolution when measuring pixel dimensions.
2. Record the timestamp for every observation.
3. Do not estimate values that cannot be measured reliably.
4. Use missing values for unavailable measurements.
5. Record whether a measurement comes from a single frame or multiple frames.
6. Do not interpret screen brightness as actual thermal energy.
7. Keep visual observations separate from real-world nuclear measurements.

## Important Limitation

The measurements describe the film's visual representation. They do not directly measure the physical energy, temperature or radiation of Godzilla's atomic breath.