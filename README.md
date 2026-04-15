# MeSeq

M1 baseline scaffold for the MeSeq desktop project.

## Current Scope

- Python core engine package under `src/meseq`
- JSON persistence with validation and recovery support
- unit tests for the M1 foundation

## Run Tests

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
```
