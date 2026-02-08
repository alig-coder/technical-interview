from python_http_client import Client

from app.models import Vehicle, Location, LocationCreate, VehicleCreate
import json


class HttpService:

    def __init__(self, base_url):
        self.client = Client(host= base_url)

    def create_vehicle(self, vehicle_number: str) -> int:
        vehicle = VehicleCreate(number_plate=vehicle_number)
        response = self.client.vehicles.post(
            vehicle.model_dump(mode="json")
        )
        vehicle_data = json.loads(response.body)
        return vehicle_data["id"]

    def post_location(self, vehicle_id: int, lat: float, lon: float, hae: float) -> None:
        location = LocationCreate(
            lat=lat,
            lon=lon,
            hae=hae,
        )
        self.client.vehicles._(vehicle_id).locations.post(
            location.model_dump(mode="json")
        )
