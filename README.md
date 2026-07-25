# android-adb-dependency-readiness-checker-20260725

Finds scripts and docs that depend on fragile on-device ADB workflows and prints a migration readiness report.

## Pain point
Android platform changes can break developer automation that assumes adb is available everywhere.

## Why now
Hacker News highlighted Android on-device ADB restrictions today; teams need a fast audit before CI and device workflows break.

## Install / run
Requires Python 3.11+ only.

```bash
python android_adb_dependency_readiness_checker.py --help
python android_adb_dependency_readiness_checker.py examples/android-workflow.txt
```

## Example
Input: `examples/android-workflow.txt`

```bash
python android_adb_dependency_readiness_checker.py examples/android-workflow.txt
```

## Self-check
```bash
python -m unittest discover -s tests
```

## Roadmap
- Add Gradle task discovery
- Export GitHub issue templates
- Support allowlist policies

## License
MIT
