# 09 · Bug management

## Sample issue: Incorrect patient invoice

- **Problem:** Tax is calculated before the discount.
- **Reproduce:** Subtotal 100, discount 10, tax 10%.
- **Actual:** 100. **Expected:** 99.
- **Impact:** Patient is overcharged by 1.
- **Labels:** `bug`, `billing`
- **Milestone:** M2 · Billing

## Sample sequence

1. Create branch `fix/billing-calculation`.
2. Correct the calculation: discount first, then tax.
3. Verify: (100 − 10) + 10% = **99**.
4. Commit: `Fix invoice calculation`.
5. Open a PR with **Closes #6** in the description.
6. Review and merge; GitHub closes issue #6 automatically.

The numbers and issue reference are examples, not a real incident or merged fix.
