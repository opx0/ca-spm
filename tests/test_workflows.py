import unittest
from datetime import datetime, timedelta, timezone

from hospital.appointments import Appointments
from hospital.billing import invoice_total
from hospital.pharmacy import Pharmacy


class WorkflowTests(unittest.TestCase):
    def test_pharmacy_rejects_overspend_without_changing_stock(self):
        pharmacy = Pharmacy()
        pharmacy.add("medicine", 2)
        with self.assertRaises(ValueError):
            pharmacy.dispense("medicine", 3)
        self.assertEqual(pharmacy.stock["medicine"], 2)

    def test_invoice_discount_precedes_half_up_tax(self):
        self.assertEqual(invoice_total(10000, 1000, 10), 9900)
        self.assertEqual(invoice_total(5, tax_percent=10), 6)
        for args in [(-1, 0, 0), (2, 3, 0), (1, 0, 101)]:
            with self.assertRaises(ValueError):
                invoice_total(*args)

    def test_emergency_notifies_without_patient_identity(self):
        appointments = Appointments()
        start = datetime.now(timezone.utc)
        appointments.book("synthetic patient", "doctor", start, emergency=True)
        self.assertEqual(len(appointments.notifications), 1)
        self.assertNotIn("patient", appointments.notifications[0])
        with self.assertRaises(ValueError):
            appointments.book("other", "doctor", start.astimezone(timezone(timedelta(hours=1))), emergency=False)
        self.assertEqual(len(appointments.notifications), 1)


if __name__ == "__main__":
    unittest.main()
