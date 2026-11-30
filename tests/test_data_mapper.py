import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from data_mapper import (
    load_packet,
    map_processor_to_writer_packet,
    map_reader_to_json_packet,
    save_packet,
)


class TestDataMapper(unittest.TestCase):
    def test_map_reader_to_json_packet(self):
        packet = map_reader_to_json_packet("input.txt", "abc", "a", "b")
        self.assertEqual(packet["protocol_version"], "1.0")
        self.assertEqual(packet["source_file"], "input.txt")
        self.assertEqual(packet["payload"]["body"], "abc")
        self.assertEqual(packet["payload"]["char_length"], 3)

    def test_map_processor_to_writer_packet(self):
        req = {"protocol_version": "1.0"}
        resp = map_processor_to_writer_packet(req, "bbc", 1)
        self.assertEqual(resp["status"], "PROCESSED")
        self.assertEqual(resp["stats"]["replacements"], 1)
        self.assertEqual(resp["stats"]["final_length"], 3)
        self.assertEqual(resp["result_body"], "bbc")

    def test_save_and_load_packet(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            pkt_file = Path(tmpdir) / "packet.json"
            data = {"protocol_version": "1.0", "status": "OK"}
            save_packet(data, str(pkt_file))
            loaded = load_packet(str(pkt_file))
            self.assertEqual(loaded, data)


if __name__ == "__main__":
    unittest.main()
