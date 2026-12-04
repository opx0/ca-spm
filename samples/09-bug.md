# 09 · Bug management

- [Issue #6](https://github.com/opx0/ca-spm/issues/6): invoice overcharges the patient.
- Subtotal 100, discount 10, tax 10%: incorrect 100; expected **99**.
- Branch: `fix/billing-calculation`; fix: discount before tax.
- Change `modules/billing.md`; record checks in `checks/billing.md`.
- Review and merge the PR containing `Closes #6`.
