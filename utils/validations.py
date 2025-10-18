def assert_status_code(response, expected):
    actual = response.status_code
    assert actual == expected, f"Expected {expected}, got {actual}. Body: {getattr(response, 'text', None)}"
