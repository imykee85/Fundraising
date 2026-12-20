# Fundraising

Planning and tooling for fundraising across our apps.

- [Fundraising plan](docs/fundraising-plan.md): channels on existing platforms, our own system, and open questions.
- [Progress tracker](tracker/tracker.py): records contributions and shows progress toward $1M by channel and currency. Usage: `python3 tracker/tracker.py report` or `add --channel donation --amount 25 --currency EUR --usd 27.10`. Data is stored in `tracker/ledger.csv`.
