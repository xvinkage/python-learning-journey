from main import text_to_morse, decode_message


def test_text_encode():
    assert text_to_morse("SOS") == "... --- ..."


def test_decode():
    assert decode_message("... --- ...") == "SOS"