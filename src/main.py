from file_reader import read_text_file
from file_processor import find_and_replace
from file_writer import write_text_file
from data_mapper import (
    map_reader_to_json_packet,
    map_processor_to_writer_packet,
    save_packet,
    load_packet,
)


def run_protocol_integration(
    input_path: str, output_path: str, target: str, replacement: str
) -> dict:
    req_exchange = "exchange_request.json"
    res_exchange = "exchange_response.json"

    raw_text = read_text_file(input_path)
    request_packet = map_reader_to_json_packet(input_path, raw_text, target, replacement)
    save_packet(request_packet, req_exchange)

    incoming = load_packet(req_exchange)
    updated_text, count = find_and_replace(
        incoming["payload"]["body"],
        incoming["payload"]["search_query"],
        incoming["payload"]["replace_value"],
    )
    response_packet = map_processor_to_writer_packet(incoming, updated_text, count)
    save_packet(response_packet, res_exchange)

    final_data = load_packet(res_exchange)
    write_text_file(output_path, final_data["result_body"])

    return final_data


if __name__ == "__main__":
    write_text_file("sample_input.txt", "Интеграция модулей работает. Интеграция завершена.")
    result = run_protocol_integration(
        "sample_input.txt", "sample_output.txt", "Интеграция", "Сборка"
    )
    print("Итоговый пакет ответа:", result)



