# ca-spm

A simple hospital project management assignment, in sequence.
Markdown files stand in for application changes; no software installation is needed.

## 07 · Repository management
- [10 issues](https://github.com/opx0/ca-spm/issues?q=is%3Aissue) track the work.
- [Custom labels](https://github.com/opx0/ca-spm/labels) identify features, bugs and modules.
- [3 milestones](https://github.com/opx0/ca-spm/milestones?state=all) track core modules, billing and integration.

## 08 · Collaborative development
- **opx0:** pharmacy; **Abhishek (Z3R0LAB):** appointments.
- Each module gets a separate branch, Markdown change, commit and PR.
- Review comments precede merges into main.

## 09 · Bug management
- Billing example: subtotal 100, discount 10, tax 10%.
- Fix the incorrect invoice of 100 to the correct total of **99**.
- The bug-fix PR uses `Closes #6`.

## 10 · Integration
- Record an emergency appointment story and corresponding task.
- Connect the records to a GitHub issue, feature branch, commit and PR.
- Jira/Asana records are local samples, not live external records.

## Files
- [Repository](samples/07-repository.md)
- [Collaboration](samples/08-collaboration.md)
- [Billing bug](samples/09-bug.md)
- [Integration](samples/10-integration.md)
- `modules/`: two-line module changes.
- `checks/`: short manual acceptance checks.

## Working method
- Pick an issue → branch → edit Markdown → commit → PR → review → merge.
- PR closing keywords update issues and milestone progress automatically.
- Two-account commit attribution is simulated with permission; PR actions use opx0.
- Review comments are agent self-reviews, not independent account approvals.
