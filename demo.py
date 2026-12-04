"""Run a synthetic pharmacy, booking and invoice example."""

from datetime import datetime, timezone

from hospital.appointments import Appointments
from hospital.billing import invoice_total
from hospital.pharmacy import Pharmacy

pharmacy = Pharmacy()
pharmacy.add("sample medicine", 10)
pharmacy.dispense("sample medicine", 2)

appointments = Appointments()
appointments.book("demo patient", "doctor 1", datetime.now(timezone.utc), emergency=True)

print(f"Stock remaining: {pharmacy.stock['sample medicine']}")
print(f"Reception notifications: {len(appointments.notifications)}")
print(f"Example invoice: {invoice_total(10000, 1000, 10)} minor units")
