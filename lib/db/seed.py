from lib.models import Crop
from lib.db.base import session, Base, engine

def seed():
    # Create tables if they don’t exist
    Base.metadata.create_all(bind=engine)

    crops = [
        Crop(name="Maize", season="Long Rains", yield_estimate=25),
        Crop(name="Beans", season="Short Rains", yield_estimate=10),
        Crop(name="Wheat", season="Cold Season", yield_estimate=30),
    ]

    session.add_all(crops)
    session.commit()
    print("✅ Database seeded successfully!")

if __name__ == "__main__":
    seed()
