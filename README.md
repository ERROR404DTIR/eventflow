# eventflow

> Check an event run-sheet for overlapping stage tasks and calculate its finish time.

![eventflow workflow](assets/flow.svg)

## Why it exists

Check an event run-sheet for overlapping stage tasks and calculate its finish time. The tool reads a local CSV file, validates the required columns and produces a machine-readable JSON report. Your data stays on your computer.

## Features

- Standard-library only; no third-party packages.
- Clear errors for missing columns and invalid values.
- JSON output for further processing, with optional file export.
- Repeatable unit test and a small sample dataset.

## Requirements

- Python 3.9 or newer.

## Run

```bash
python3 main.py sample.csv
python3 main.py sample.csv --output report.json
python3 -m unittest discover -s tests -v
```

## Input format

Required CSV columns: `task,start,duration_min`.

Example:

```csv
task,start,duration_min
Doors,2026-10-01T18:00:00,30
Show,2026-10-01T18:30:00,60
```

## Project layout

```text
main.py
sample.csv
tests/test_main.py
assets/flow.svg
LICENSE
```

## Design notes

The program does not modify the source CSV. Invalid numeric values, dates and domain-specific constraints stop the run with a non-zero exit code rather than silently producing a misleading report.

## Contributing

Issues and focused pull requests are welcome. Please include a test for every behaviour change.

## License

MIT. See [LICENSE](LICENSE).
