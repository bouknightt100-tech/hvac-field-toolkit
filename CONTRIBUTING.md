# Contributing

Thanks for helping build tools technicians actually use.

## Ground rules

- **No invented specifications.** Formulas must be standard, checkable math.
  Manufacturer target values belong in manufacturer documentation, not in
  this repo. If you add a constant, cite where it comes from.
- **Field-first.** Contributions should work offline, print cleanly, and be
  usable with gloves on and a customer watching.
- **Templates welcome.** Diagnostic sheets, checklists, and intake forms
  from real field work are especially valuable. Remove any customer or
  employer information before submitting.

## Development

```bash
cd src && python -m hvac_field_toolkit superheat --line-temp 58 --sat-temp 45
python -m pytest ../tests   # or run the test file directly
```

Keep calculators dependency-free (standard library only) and add a test for
every new formula.
