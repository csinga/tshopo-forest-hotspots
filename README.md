# Patterns of clearing in Tshopo

Tshopo, DR Congo · Concession monitoring

Satellite observations help separate recurring disturbance from newly affected parts of a concession.

I mapped concentrations of forest loss in and around concession boundaries. Comparing successive periods highlights places that merit field review. The public example retains the annual sequence for each area so a short, intense event can be distinguished from a persistent pattern.

[![Forest disturbance and concession boundaries in Tshopo](https://csinga.github.io/previews/tshopo-1.jpg)](https://csinga.github.io/media/tshopo-1.jpg)

[Portfolio study](https://csinga.github.io/projects/tshopo/) · [Plate 1](https://csinga.github.io/media/tshopo-1.jpg) · [Plate 2](https://csinga.github.io/media/tshopo-2.jpg)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

Area A crosses the cutoff in three years, with a current streak of two. Area B has the larger latest loss but a shorter streak.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python persistence.py
python persistence.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](persistence.py) · [Tests](test_persistence.py)

## How it works

Each record gives annual loss as a percentage of forest present at the beginning of that year. Enter consecutive calendar years, filling missing observations with null. The classifier looks for consecutive high years ending in the latest period and also reports total high years. A gap breaks the run.

## Interpretation and limits

The share threshold is configurable. Vary it and compare results. Missing observations cannot establish a new hotspot, and repeated loss within one concession may occur in different parts of it.

Author · Cedric Singa
