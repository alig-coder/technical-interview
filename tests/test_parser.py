import pytest
from solution.parser import Parser

# Dummy NMEA sentences for testing
SAMPLE_SENTENCES = [
    "$GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47",
    "$GPGGA,123520,5107.000,N,00131.000,W,1,05,1.0,123.4,M,50.0,M,,*48"
]

def test_decode_nmea():
    parser = Parser()
    for line in SAMPLE_SENTENCES:

        nmea = parser.decode_nmea(line)

        assert hasattr(nmea, 'lat') and isinstance(nmea.lat, float)
        assert hasattr(nmea, 'lon') and isinstance(nmea.lon, float)
        assert hasattr(nmea, 'alt') and isinstance(nmea.alt, float)
        assert hasattr(nmea, 'sep') and isinstance(nmea.sep, float)