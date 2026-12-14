from __future__ import annotations

from pathlib import Path

import pytest

from racket_list.examples_loader import (
    ExampleParseError,
    load_examples_catalog,
    parse_code_line_to_expression_line,
    validate_examples_catalog,
)


def test_examples_catalog_loads_test_owned_examples(tmp_path: Path):
    content = """<?xml version=\"1.0\" encoding=\"UTF-8\"?>
<doc name=\"Basics\" version=\"1.0\"/>
<example name=\"range\" v=\"1.1\">(filter even? (range 0 20 3))</example>
<example name=\"addition\">(+ 1 2)</example>
"""
    sample = tmp_path / "basics.xml"
    sample.write_text(content, encoding="utf-8")

    groups = load_examples_catalog(tmp_path)

    assert groups
    basics = next((g for g in groups if g.name == "Basics"), None)
    assert basics is not None
    assert basics.version == "1.0"
    assert len(basics.examples) >= 2

    range_example = next((e for e in basics.examples if e.name == "range"), None)
    assert range_example is not None
    assert range_example.resolved_version == "1.1"
    assert range_example.key == "Basics/range"
    assert range_example.expression_lines

    addition_example = next((e for e in basics.examples if e.name == "addition"), None)
    assert addition_example is not None
    assert addition_example.resolved_version == "1.0"


def test_parse_code_line_supports_generated_builder_shape():
    line = parse_code_line_to_expression_line("(map x (list 1 2 3))")

    labels = [p["label"] for p in line]
    categories = [p["category"] for p in line]

    assert labels == ["map", "x", "list", "1", "2", "3"]
    assert categories == ["function", "variable", "keyword", "number", "number", "number"]


def test_parse_code_line_rejects_unknown_head_symbol():
    with pytest.raises(ExampleParseError, match="Unsupported expression head"):
        parse_code_line_to_expression_line("(foobar 1 2)")


def test_examples_file_rejects_multiple_doc_declarations(tmp_path: Path):
    content = """<?xml version=\"1.0\" encoding=\"UTF-8\"?>
<doc name=\"Basics\" version=\"1.0\"/>
<doc name=\"Again\" version=\"1.0\"/>
<example name=\"x\">(list 1)</example>
"""
    sample = tmp_path / "bad.xml"
    sample.write_text(content, encoding="utf-8")

    errors = validate_examples_catalog(tmp_path)
    assert errors
    assert "exactly one doc declaration" in errors[0]


def test_examples_file_accepts_single_paired_doc_tag(tmp_path: Path):
    content = """<?xml version=\"1.0\" encoding=\"UTF-8\"?>
<doc name=\"PairGroup\" version=\"2.0\">
  <example name=\"pair-case\">(filter odd? (range 0 9 1))</example>
</doc>
"""
    sample = tmp_path / "pair.xml"
    sample.write_text(content, encoding="utf-8")

    errors = validate_examples_catalog(tmp_path)
    assert errors == []


def test_examples_file_rejects_builder_incompatible_number(tmp_path: Path):
    content = """<?xml version=\"1.0\" encoding=\"UTF-8\"?>
<doc name=\"Numbers\" version=\"1.0\"/>
<example name=\"bad-num\">(list 1000)</example>
"""
    sample = tmp_path / "num.xml"
    sample.write_text(content, encoding="utf-8")

    errors = validate_examples_catalog(tmp_path)
    assert errors
    assert "Unsupported number literal" in errors[0]


def test_examples_file_rejects_non_self_doc_without_closing_tag(tmp_path: Path):
    content = """<?xml version=\"1.0\" encoding=\"UTF-8\"?>
<doc name=\"Reducers\" version=\"1.0\">
<example name=\"fold\">(foldr + 0 (list 1 2 3))</example>
"""
    sample = tmp_path / "doc_missing_close.xml"
    sample.write_text(content, encoding="utf-8")

    errors = validate_examples_catalog(tmp_path)
    assert errors
    assert "non-self-closing <doc ...> must have a closing </doc>" in errors[0]


def test_examples_file_rejects_example_outside_paired_doc(tmp_path: Path):
    content = """<?xml version=\"1.0\" encoding=\"UTF-8\"?>
<doc name=\"Reducers\" version=\"1.0\">
  <example name=\"inside\">(list 1 2 3)</example>
</doc>
<example name=\"outside\">(list 4 5 6)</example>
"""
    sample = tmp_path / "example_outside_doc.xml"
    sample.write_text(content, encoding="utf-8")

    errors = validate_examples_catalog(tmp_path)
    assert errors
    assert "all examples must be inside this block" in errors[0]


def test_examples_file_rejects_unpaired_example_tag(tmp_path: Path):
    content = """<?xml version=\"1.0\" encoding=\"UTF-8\"?>
<doc name=\"Reducers\" version=\"1.0\"/>
<example name=\"open-only\">(list 1 2 3)
"""
    sample = tmp_path / "example_unpaired.xml"
    sample.write_text(content, encoding="utf-8")

    errors = validate_examples_catalog(tmp_path)
    assert errors
    assert "matching </example> closing tag" in errors[0]


def test_examples_file_rejects_self_closing_example_tag(tmp_path: Path):
    content = """<?xml version=\"1.0\" encoding=\"UTF-8\"?>
<doc name=\"Reducers\" version=\"1.0\"/>
<example name=\"self-close"/>
"""
    sample = tmp_path / "example_self_closing.xml"
    sample.write_text(content, encoding="utf-8")

    errors = validate_examples_catalog(tmp_path)
    assert errors
    assert "explicit opening and closing tags" in errors[0]
