
import asyncio

class Hospital:
    def __init__(self):
        self.appointments = []

    async def book_appointment(self, patient, doctor, date):
        print(f"\nBooking appointment for {patient}...")

        await asyncio.sleep(2)

        appointment = {
            "patient": patient,
            "doctor": doctor,
            "date": date
        }

        self.appointments.append(appointment)

        print(f"Appointment booked for {patient}!")

    async def show_appointments(self):
        print("\nFetching appointments...")
        await asyncio.sleep(1)

        for appointment in self.appointments:
            print("\nPatient:", appointment["patient"])
            print("Doctor:", appointment["doctor"])
            print("Date:", appointment["date"])


async def main():
    hospital = Hospital()

    await asyncio.gather(
        hospital.book_appointment(
            "Rahul", "Dr. Sharma", "20-12-2026"
        ),
        hospital.book_appointment(
            "Amit", "Dr. Verma", "21-12-2026"
        ),
        hospital.book_appointment(
            "Priya", "Dr. Singh", "22-12-2026"
        )
    )

    await hospital.show_appointments()


asyncio.run(main())
