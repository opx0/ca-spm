# ca-spm

Small hospital-management demo for SPM tasks **07–10**.
Python 3.12+, standard library only.

## Run

```sh
git clone https://github.com/opx0/ca-spm.git
cd ca-spm
python3 demo.py
python3 -m unittest discover -v
```

## Modules

| File | Purpose |
|---|---|
| `hospital/pharmacy.py` | Add and dispense medicine stock safely |
| `hospital/appointments.py` | Book appointments; reject doctor conflicts; notify reception of emergencies |
| `hospital/billing.py` | Calculate discounted, taxed invoices using integer minor units |
| `demo.py` | Run a synthetic patient example |
| `tests/` | Validation, workflow and billing regression tests |

**Billing rule:** subtract the discount, calculate tax, round tax half-up.
Example: 10000 − 1000 + 10% tax = **9900** minor units.
Appointments use timezone-aware timestamps and exact-start conflict checks.

## Development

1. Pick an [issue](https://github.com/opx0/ca-spm/issues).
2. Create a branch: `feat/pharmacy`, `feat/appointments`,
   `fix/billing-total` or `feat/emergency-notifications`.
3. Make a focused commit and run the tests.
4. Open a PR with evidence and `Closes #<issue>`.
5. Request the other developer's review; merge approved code into `main`.

Use clear names, standard-library code and a regression test for each bug.
Never commit credentials or real patient data. CI runs tests on pushes and PRs.

## Progress

- [10 issues](https://github.com/opx0/ca-spm/issues?q=is%3Aissue)
- [Custom labels](https://github.com/opx0/ca-spm/labels)
- [3 milestones](https://github.com/opx0/ca-spm/milestones?state=all):
  core modules → billing correction → collaboration/integration
- [Pull requests](https://github.com/opx0/ca-spm/pulls?q=is%3Apr)
- [Task evidence](docs/tasks.md) · [Jira/Asana traceability](docs/integrations.md)

Milestone completion follows closed issues. External-access blockers stay open.

## Limits

Teaching demo, **not a clinical system**. All state and notifications are in memory;
there is no login, database, email/SMS delivery or concurrent-booking protection.
Bookings have no duration. Tax treatment is a demo rule, not jurisdiction-specific
accounting advice. Use synthetic data only.

The second developer and live Jira/Asana links are pending; see issues
[#10](https://github.com/opx0/ca-spm/issues/10) and
[#9](https://github.com/opx0/ca-spm/issues/9).
