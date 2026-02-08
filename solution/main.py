import json
import os
from solution.http_service import HttpService
from solution.parser import Parser
from solution.reader import Reader

if __name__ == "__main__":
    httpservice = HttpService(base_url="http://127.0.0.1:8000")
    parser = Parser()
    dir_path = os.path.dirname(os.path.realpath(__file__))
    dir_path = dir_path + "/../output.nmea"
    reader = Reader(dir_path)
    # Create vehicle
    vehicle_id = httpservice.create_vehicle("HK25 UEL")
    decoded_lines = reader.readlines()
    for line in decoded_lines:
        nmea = parser.decode_nmea(line)
        #httpservice.createLocation(nmea.lat,nmea.lon,nmea.height)
        v = nmea.__dict__

        lat =  None if str(v.get("lat")) == "None" else float(str(v.get("lat")))
        lon = None if str(v.get("lon")) == "None" else float(str(v.get("lon")))
        alt = None if str(v.get("alt")) == "None" else float(str(v.get("alt")))
        sep = None if str(v.get("sep")) == "None" else float(str(v.get("sep")))


        if(lat is None or lon is None or alt is None or sep is None):
            continue
        height = alt - sep
        httpservice.post_location(
            vehicle_id=vehicle_id,
            lat=lat,
            lon=lon,
            hae=height
        )
