from pynmeagps import NMEAReader, VALNONE

class Parser:
    def decode_nmea(self, encoded_string):

        return NMEAReader.parse(encoded_string, validate=VALNONE)
