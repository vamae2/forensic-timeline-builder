# Windows Forensic Incident Timeline Builder

A Python command-line tool for reconstructing incident timelines from digital evidence and security event data.

The goal is to combine events from different sources into a chronological timeline while preserving evidence integrity and traceability.

> **Status: Development**
>
> The first release will support synthetic CSV event data. Browser history and Windows Event Log support will follow in later releases.

## Overview

During forensic investigations, relevant events are often scattered across multiple sources with different timestamp formats and data structures.

This project aims to simplify timeline reconstruction by normalizing timestamps to UTC, sorting events chronologically and preserving references to their original evidence.

## Example

### Input - `events.csv`

```csv
timestamp,event_type,message
2025-01-15T10:22:00Z,process.start,Suspicious process started
2025-01-15T11:17:00+01:00,login.success,User login succeeded
2025-01-15T10:15:00Z,login.failure,User login failed
```

### Expected Timeline

| Timestamp (UTC)     | Event type    | Description                |
| ------------------- | ------------- | -------------------------- |
| 2025-01-15 10:15:00 | login.failure | User login failed          |
| 2025-01-15 10:17:00 | login.success | User login succeeded       |
| 2025-01-15 10:22:00 | process.start | Suspicious process started |

This example demonstrates timestamp normalization and chronological sorting. Exported events will also include evidence references and source information.

## Roadmap

### v0.1.0 - Core Timeline Builder

- [ ] Command-line interface
- [ ] CSV parsing and input validation
- [ ] UTC timestamp normalization
- [ ] Chronological sorting
- [ ] SHA-256 source file hashing
- [ ] Evidence record references
- [ ] CSV export and execution summary
- [ ] Automated testing and CI

### v0.2.0 - Browser History

- [ ] Chromium browser history parser
- [ ] SQLite database validation
- [ ] Browser timestamp conversion
- [ ] URL, page title and visit record extraction
- [ ] Synthetic test database

### v0.3.0 - Search and Multiple Sources

- [ ] JSON input and output
- [ ] Multiple evidence sources
- [ ] Keyword, date range and event type filtering

### v0.4.0 - Windows Event Logs

- [ ] EVTX file parsing
- [ ] Successful logons (4624)
- [ ] Failed logons (4625)
- [ ] Process creation (4688)
- [ ] Event record and provider references

### v1.0.0 - Stable Release

- [ ] Validation against forensic reference datasets
- [ ] Comparison with established forensic tools
- [ ] Performance testing
- [ ] Documentation and known limitations

## Event Schema

All parsers will use a common event structure.

| Field           | Description               |
| --------------- | ------------------------- |
| `timestamp_utc` | Normalized UTC timestamp  |
| `timestamp_raw` | Original timestamp        |
| `event_type`    | Event category            |
| `message`       | Event description         |
| `source_name`   | Evidence source           |
| `source_type`   | Input format              |
| `source_sha256` | Source file hash          |
| `source_ref`    | Original record reference |

### Timestamp Handling

Each event stores two timestamps:

| Field           | Type                    | Purpose                                       |
| --------------- | ----------------------- | --------------------------------------------- |
| `timestamp_raw` | String                  | Original timestamp as provided by the source. |
| `timestamp_utc` | Timezone-aware datetime | Event timestamp converted to UTC.             |

The original timestamp is kept unchanged, including its format, UTC offset and precision.

UTC allows events from different time zones to be compared and sorted consistently.

#### Normalization Examples

| Original timestamp          | Normalized UTC timestamp   |
| --------------------------- | -------------------------- |
| `2025-01-15T10:15:00Z`      | `2025-01-15T10:15:00Z`     |
| `2025-01-15T11:17:00+01:00` | `2025-01-15T10:17:00Z`     |
| `2025-01-15T05:22:00-05:00` | `2025-01-15T10:22:00Z`     |
| `2025-01-15T10:15:00.123Z`  | `2025-01-15T10:15:00.123Z` |
| `2025-01-16T00:30:00+02:00` | `2025-01-15T22:30:00Z`     |

#### Validation and Assumptions

- Raw timestamps must not be empty or contain only whitespace.
- Normalized timestamps must be timezone-aware with a UTC offset of zero.
- Synthetic CSV timestamps must include an explicit offset or UTC designator (`Z`).
- Conversion must not depend on the system's local timezone.

The event model validates both fields independently. Parsing and UTC conversion will be implemented separately.

Normalization preserves the recorded point in time but does not correct inaccurate source clocks or guarantee timestamp accuracy.

## Architecture

The application will be divided into independent components for parsing, timestamp normalization, evidence handling, timeline processing and exporting.

This keeps the code easier to maintain, test and extend as new evidence formats are introduced.

## Evidence Handling

- Treat evidence files as read-only.
- Work with supplied evidence copies.
- Preserve original timestamps and duplicate events.
- Calculate SHA-256 hashes of source files.
- Maintain references to original evidence records.
- Report invalid records without silently discarding them.
- Use synthetic or publicly approved test data.
- Never overwrite evidence files.

File hashing helps verify content integrity but does not replace proper evidence acquisition or chain-of-custody procedures.

## Limitations

- Synthetic CSV timestamps must include an explicit UTC offset or UTC designator.
- Source system clocks may be inaccurate.
- Chronological proximity does not establish causation.
- The tool does not automatically identify malicious activity.
- Live evidence acquisition and deleted artifact recovery are outside the initial scope.
- The project has not yet been validated for operational forensic investigations.

## Technology Stack

- **Python** - Core application
- **SQLite** - Browser history analysis
- **pytest** - Automated testing
- **Ruff** - Linting and formatting
- **GitHub Actions** - Continuous integration
- **Git** - Version control

## Development Setup

### Requirements

- Python 3.12+
- pip
- Git

The project uses setuptools (77.0.3+) and a `src/` package layout.

### Environment Setup

1. Clone the repository.
2. Open the project in your preferred editor.
3. Create and activate a `.venv` virtual environment.
4. Install the project in editable mode with its development dependencies:
   ```powershell
   python -m pip install -e ".[dev]"
   ```
5. Run the test suite:
   ```powershell
   python -m pytest
   ```
6. Verify that `forensic_timeline_builder` can be imported from outside the repository.

### Dependencies

The application has no third-party runtime dependencies.

Development dependencies are listed in the `dev` extra in `pyproject.toml`:

- `pytest` - automated testing
- `pytest-cov` - coverage reporting
- `ruff` - linting and formatting

## Testing and Validation

### Running Tests Locally

Activate the virtual environment and install the project with its development dependencies:

`python -m pip install -e ".[dev]"`

Run the tests from the repository root:

`python -m pytest`

### Continuous Integration

The [CI workflow](.github/workflows/ci.yml) runs on every push and pull request using Python 3.12 on Ubuntu and Windows.

It installs development dependencies, checks linting and formatting with Ruff, and runs pytest with coverage. All checks must pass.

### Test Coverage

Coverage is reported automatically, showing statement coverage and untested lines.

### Test Conventions

- Tests are located in `tests/`.
- Test files follow the `test_*.py` pattern.
- Test functions start with `test_`.
- Test classes start with `Test`.

### Validation Strategy

Testing will cover input validation, timestamp conversion, evidence integrity and complete processing workflows on Windows and Linux.

Future releases will be evaluated against documented forensic datasets and compared with established tools. Known discrepancies and limitations will be documented.

## Local Development Data

The following directories are excluded from version control:

| Directory   | Purpose                  |
| ----------- | ------------------------ |
| `evidence/` | Local evidence           |
| `output/`   | Generated timelines      |
| `reports/`  | Investigation reports    |
| `cases/`    | Investigation workspaces |

Keep private forensic evidence outside the repository whenever possible. Only commit synthetic or approved public test data.

## Usage

CLI instructions will be added with the first functional release.

## References

This project takes inspiration from established digital forensic tools and resources:

- [Volatility_3](https://github.com/volatilityfoundation/volatility3)
- [Plaso / log2timeline](https://github.com/log2timeline/plaso)
- [Plaso Documentation](https://plaso.readthedocs.io/en/latest)
- [The Sleuth Kit](https://github.com/sleuthkit/sleuthkit)
- [NIST Computer Forensic Reference Data Sets](https://www.nist.gov/itl/ssd/computer-forensic-reference-data-set-cfreds)

## Ethical Use

This project is intended for authorized digital forensic analysis, incident response, research and education. Only process evidence you have permission to access.

## Contributing

<!-- Suggestions, contributions and bug reports are welcome through GitHub Issues. Please use synthetic data when reporting issues and avoid sharing sensitive evidence. -->

For now, I'm developing this project independently to complete the planned roadmap. Contributions will be welcome once v1.0.0 is released.

## License

Licensed under the MIT License. See [LICENSE](LICENSE) for details.
