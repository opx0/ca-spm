"""Invoice totals in integer minor currency units."""


def invoice_total(subtotal, discount=0, tax_percent=0):
    if subtotal < 0 or not 0 <= discount <= subtotal or not 0 <= tax_percent <= 100:
        raise ValueError("invalid subtotal, discount or tax rate")
    taxable = subtotal - discount
    tax = (taxable * tax_percent * 2 + 100) // 200
    return taxable + tax
