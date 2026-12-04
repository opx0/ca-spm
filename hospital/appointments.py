"""In-memory appointment booking and emergency inbox."""

from datetime import datetime


class Appointments:
    def __init__(self):
        self.bookings = []
        self.notifications = []

    def book(self, patient, doctor, starts_at, emergency=False):
        if not patient or not doctor or not isinstance(starts_at, datetime):
            raise ValueError("patient, doctor and timestamp are required")
        if starts_at.tzinfo is None or starts_at.utcoffset() is None:
            raise ValueError("timestamp must include a timezone")
        if any(b["doctor"] == doctor and b["starts_at"] == starts_at
               for b in self.bookings):
            raise ValueError("doctor is already booked at that time")
        booking = {"patient": patient, "doctor": doctor, "starts_at": starts_at}
        self.bookings.append(booking)
        if emergency:
            self.notifications.append({
                "doctor": doctor, "starts_at": starts_at, "emergency": True,
            })
        return booking
