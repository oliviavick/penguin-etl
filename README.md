# Penguin ETL Pipeline

## Project Overview

This project uses a containerized ETL pipeline to analyze the
Palmer Penguins dataset that i chose. The pipeline calculates the variables average
body mass and number of penguins by species and island.

## Data Source

Palmer Penguins dataset:
https://github.com/allisonhorst/palmerpenguins

The original dataset contains 344 penguin observations.
The dataset is available under the CC0 license.

## Architecture

![Pipeline Architecture](assets/architecture.svg)

## ETL Process

- Extract: Read the original CSV file using Pandas.
- Transform: Remove invalid or missing body mass values,
  convert grams to kilograms, and group by species and island.
- Load: Save the summarized data to output/summary.csv.

## Build the Docker Image

```bash
docker build -t penguin-etl:1.0 .
```

## Run the Pipeline

```bash
docker run --rm -v "$PWD/output:/app/output" penguin-etl:1.0
```

The mounted output directory allows the results to remain
available after the container exits.

## Automated Testing

```bash
docker run --rm penguin-etl:1.0 python -m pytest tests/ -v
```

All five automated tests passed, covering extraction,
transformation, invalid data, loading, and the complete
ETL process.

## Results and Run Metrics

| Metric | Result |
|---|---:|
| Records read | 344 |
| Records rejected | 2 |
| Valid records | 342 |
| Summary records written | 5 |
| Execution time | 0.026 seconds |
| Automated tests passed | 5/5 |

Execution time may vary between runs.

## Technologies Used

- Python 3.12
- Pandas
- Pytest
- Docker
- Rancher Desktop

## Credits

Dataset provided by the Palmer Penguins project by
Allison Horst, Alison Hill, and Kristen Gorman.

## License

MIT License. See LICENSE for details.

## GitHub Container Registry

I published my Docker image to GitHub Container Registry
so that other users can run my penguin ETL pipeline without
having to build the Docker image.

The image is publicly available and can be downloaded using:

```bash
docker pull ghcr.io/oliviavick/penguin-etl:1.0
```

To run the pipeline and save the output locally-

```bash
mkdir -p output
docker run --rm -v "$PWD/output:/app/output" ghcr.io/oliviavick/penguin-etl:1.0
```

I successfully tested the published container and received
the following results-

- Records read: 344
- Records rejected: 2
- Records written: 5
- Execution time: 0.032 seconds

The results show my locally built Docker image.