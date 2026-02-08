from fastapi import FastAPI, HTTPException
from sqlmodel import select
from app.db import SessionDep
from app.models import Vehicle, Location, LocationCreate, VehicleCreate
import math

app = FastAPI()


@app.get("/vehicles", response_model=list[Vehicle])
def get_vehicles(session: SessionDep):
    return session.exec(select(Vehicle)).all()


@app.post("/vehicles", response_model=Vehicle)
def create_vehicle(session: SessionDep, vehicle: VehicleCreate):
    db_vehicle = Vehicle.model_validate(vehicle)
    session.add(db_vehicle)
    session.commit()
    session.refresh(db_vehicle)
    return db_vehicle


@app.post("/vehicles/{vehicle_id}/locations", response_model=Location)
def create_location(session: SessionDep, vehicle_id: int, location: LocationCreate):
    vehicle = session.get(Vehicle, vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")

    db_location = Location.model_validate(location, update={"vehicle_id": vehicle_id})
    session.add(db_location)
    session.commit()
    session.refresh(db_location)
    return db_location


@app.get("/vehicles/{vehicle_id}/locations", response_model=list[Location])
def get_vehicle_locations(session: SessionDep, vehicle_id: int):
    vehicle = session.get(Vehicle, vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return vehicle.locations


@app.get("/vehicles/{vehicle_id}/speed")
def get_vehicle_speed(vehicle_id: int, session: SessionDep):
    vehicle = session.get(Vehicle, vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")

    locations = session.exec(
        select(Location).where(Location.vehicle_id == vehicle_id).order_by(Location.timestamp)
    ).all()

    if len(locations) < 2:
        return {"average_speed_kmh": 0.0}

    def euclidean(lat1, lon1, lat2, lon2):
        dx = lat2 - lat1
        dy = lon2 - lon1
        return math.sqrt((dx * dx) + (dy * dy))

    speeds = []
    for i in range(1, len(locations)):
        loc1 = locations[i-1]
        loc2 = locations[i]
        distance = euclidean(loc1.lat, loc1.lon, loc2.lat, loc2.lon)
        time_hours = (loc2.timestamp - loc1.timestamp).total_seconds() / 3600
        if time_hours > 0:
            speeds.append(distance / time_hours)

    average_speed = sum(speeds) / len(speeds) if speeds else 0.0
    return {"average_speed_kmh": average_speed}
