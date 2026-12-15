"""Fill the database with an admin, a demo customer and some vehicles.

Run once:  python seed.py
Safe to run again: it skips anything that already exists.
"""
from datetime import datetime, timezone

from werkzeug.security import generate_password_hash

from app import SAMPLE_VEHICLES, create_app

# For your OWN computer only: these passwords are public (they are in the code and the README).
# Never run this against a database that a public website uses. For a hosted site, set ADMIN_PASSWORD instead.
USERS = [
    {"name": "Admin", "email": "admin@rental.pk", "password": "admin123", "role": "admin"},
    {"name": "Demo Customer", "email": "customer@rental.pk", "password": "customer123", "role": "customer"},
]

VEHICLES = SAMPLE_VEHICLES  # (make, model, year, type, plate, daily rate in PKR) - defined in app.py


def main():
    app = create_app()
    db = app.db
    for u in USERS:
        if db.users.find_one({"email": u["email"]}):
            continue
        db.users.insert_one(
            {
                "name": u["name"],
                "email": u["email"],
                "passwordHash": generate_password_hash(u["password"]),
                "role": u["role"],
                "createdAt": datetime.now(timezone.utc).replace(tzinfo=None),
            }
        )
        print("created user", u["email"])
    for make, model, year, vtype, plate, rate in VEHICLES:
        if db.vehicles.find_one({"plate": plate}):
            continue
        db.vehicles.insert_one(
            {
                "make": make,
                "model": model,
                "year": year,
                "type": vtype,
                "plate": plate,
                "dailyRate": rate,
                "status": "available",
                "createdAt": datetime.now(timezone.utc).replace(tzinfo=None),
            }
        )
        print("created vehicle", make, model, plate)
    print("Done. Log in as admin@rental.pk / admin123")


if __name__ == "__main__":
    main()
