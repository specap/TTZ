import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from file_reader import read_text_file
from file_processor import find_and_replace
from file_writer import write_text_file
from data_mapper import (
    map_reader_to_json_packet,
    map_processor_to_writer_packet,
    save_packet,
    load_packet,
)


def test_full_protocol_integration(tmp_path):

    in_file = tmp_path / "input.txt"
    out_file = tmp_path / "output.txt"
    req_json = tmp_path / "req.json"
    res_json = tmp_path / "res.json"

    in_file.write_text("Привет, мир! Тест мир.", encoding="utf-8")

    raw = read_text_file(str(in_file))
    req_packet = map_reader_to_json_packet(str(in_file), raw, "мир", "Python")
    save_packet(req_packet, str(req_json))

    loaded_req = load_packet(str(req_json))
    processed, count = find_and_replace(
        loaded_req["payload"]["body"],
        loaded_req["payload"]["search_query"],
        loaded_req["payload"]["replace_value"],
    )
    res_packet = map_processor_to_writer_packet(loaded_req, processed, count)
    save_packet(res_packet, str(res_json))

    loaded_res = load_packet(str(res_json))
    write_text_file(str(out_file), loaded_res["result_body"])

    assert count == 2
    assert loaded_res["status"] == "PROCESSED"
    assert out_file.read_text(encoding="utf-8") == "Привет, Python! Тест Python."


def test_missing_input_file_error(tmp_path):

    with pytest.raises(FileNotFoundError):
        read_text_file(str(tmp_path / "non_existent.txt"))


def test_empty_target_validation_error():

    with pytest.raises(ValueError):
        find_and_replace("Какой-то текст", "", "замена")
