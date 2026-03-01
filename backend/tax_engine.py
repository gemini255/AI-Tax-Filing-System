
def calculate_tax(salary, deduction_80c, deduction_80d):

    STANDARD_DEDUCTION = 50000

    # OLD REGIME
    total_deductions = STANDARD_DEDUCTION + deduction_80c + deduction_80d
    taxable_old = max(0, salary - total_deductions)

    tax_old = 0

    if taxable_old > 1000000:
        tax_old += (taxable_old - 1000000) * 0.30
        taxable_old = 1000000

    if taxable_old > 500000:
        tax_old += (taxable_old - 500000) * 0.20
        taxable_old = 500000

    if taxable_old > 250000:
        tax_old += (taxable_old - 250000) * 0.05

    tax_old *= 1.04

    # NEW REGIME
    taxable_new = max(0, salary - STANDARD_DEDUCTION)
    tax_new = 0

    slabs = [
        (300000, 0),
        (300000, 0.05),
        (300000, 0.10),
        (300000, 0.15),
        (300000, 0.20),
        (float("inf"), 0.30)
    ]

    remaining = taxable_new

    for slab_amount, rate in slabs:
        taxable = min(remaining, slab_amount)
        tax_new += taxable * rate
        remaining -= taxable
        if remaining <= 0:
            break

    tax_new *= 1.04

    # Decide recommended regime
    if tax_old < tax_new:
        recommended = "Old Regime"
    else:
        recommended = "New Regime"

    return {
    "old_tax": round(tax_old, 2),
    "new_tax": round(tax_new, 2),
    "recommended": recommended
}