from racket_list.rules import validate_line, validate_program


def _kw(label: str) -> dict:
    return {"category": "keyword", "label": label}


def _var(name: str) -> dict:
    return {"category": "variable", "label": name}


def _num(txt: str) -> dict:
    return {"category": "number", "label": txt}


def test_variable_disallowed_as_first_symbol_when_unbound():
    # A variable is syntactically valid as an expression, but must be defined
    # before use at the program level.
    res = validate_program([[_var("x")]])
    assert not res.ok


def test_define_makes_variable_available_for_later_lines():
    assert validate_line([_kw("define"), _var("x"), _num("1")]).ok


def test_program_rejects_using_variable_before_define():
    program = [
        [_kw("display"), _var("x")],
    ]
    res = validate_program(program)
    assert not res.ok
    assert "must be defined" in res.message


def test_program_allows_variable_after_define():
    program = [
        [_kw("define"), _var("x"), _num("1")],
        [_kw("display"), _var("x")],
    ]
    assert validate_program(program).ok


def test_list_can_contain_custom_number_text():
    # This simulates the custom number pill after the user types a value.
    assert validate_line([_kw("list"), _num("12.3")]).ok


def _op(op: str) -> dict:
    return {"category": "operator", "label": op}


def test_program_allows_param_in_function_body_without_global_define():
    program = [
        [_kw("define"), _var("square"), _var("n"), _op("*"), _var("n"), _var("n")],
        [_var("square"), _num("3")],
    ]

    res = validate_program(program)
    assert res.ok


def test_program_allows_function_define_prefix_incomplete_without_defined_before_use_error():
    # The builder constructs this pill-by-pill. At this point, the 3rd pill is a
    # parameter being introduced, not a variable-use that needs defining.
    program = [
        [_kw("define"), _var("sqr"), _var("x")],
    ]

    res = validate_program(program)
    assert res.ok


def test_program_rejects_function_call_before_define():
    program = [
        [_var("square"), _num("3")],
    ]
    res = validate_program(program)
    assert not res.ok
    assert "Function" in res.message


def test_program_allows_function_call_after_define():
    program = [
        [_kw("define"), _var("square"), _var("n"), _op("*"), _var("n"), _var("n")],
        [_var("square"), _num("3")],
    ]
    assert validate_program(program).ok


def test_program_allows_map_calling_user_defined_function():
    program = [
        [_kw("define"), _var("item"), _var("x"), _op("*"), _var("x"), _var("x")],
        [{"category": "function", "label": "map"}, _var("item"), _kw("list"), _num("1"), _num("2"), _num("3")],
    ]

    res = validate_program(program)
    assert res.ok


def test_program_allows_foldr_over_map_of_defined_function():
    program = [
        [_kw("define"), _var("item"), _var("x"), _op("*"), _var("x"), _var("x")],
        [
            {"category": "function", "label": "foldr"},
            _op("+"),
            _num("0"),
            {"category": "function", "label": "map"},
            _var("item"),
            _kw("list"),
            _num("1"),
            _num("2"),
            _num("3"),
            _num("4"),
            _num("5"),
        ],
    ]

    res = validate_program(program)
    assert res.ok


def test_program_allows_foldl_over_map_of_defined_function():
    program = [
        [_kw("define"), _var("item"), _var("x"), _op("*"), _var("x"), _var("x")],
        [
            {"category": "function", "label": "foldl"},
            _op("+"),
            _num("0"),
            {"category": "function", "label": "map"},
            _var("item"),
            _kw("list"),
            _num("1"),
            _num("2"),
            _num("3"),
            _num("4"),
            _num("5"),
        ],
    ]

    res = validate_program(program)
    assert res.ok
