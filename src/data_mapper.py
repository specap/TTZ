import json
from datetime import datetime
from pathlib import Path


def map_reader_to_json_packet(filepath: str, raw_text: str, target: str, replacement: str) -> dict:

    return {
        "protocol_version": "1.0",
        "timestamp": datetime.now().isoformat(),
        "source_file": filepath,
        "payload": {
            "body": raw_text,
            "search_query": target,
            "replace_value": replacement,
            "char_length": len(raw_text)
        }
    }


def map_processor_to_writer_packet(packet: dict, processed_text: str, count: int) -> dict:

    return {
        "protocol_version": packet["protocol_version"],
        "status": "PROCESSED",
        "stats": {
            "replacements": count,
            "final_length": len(processed_text)
        },
        "result_body": processed_text
    }


def save_packet(packet: dict, exchange_file: str) -> None:

    Path(exchange_file).write_text(
        json.dumps(packet, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )


def load_packet(exchange_file: str) -> dict:

    return json.loads(Path(exchange_file).read_text(encoding="utf-8"))
