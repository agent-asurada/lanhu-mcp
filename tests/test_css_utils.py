"""Tests for design CSS helper utilities."""

import pytest

from lanhu_mcp_server import _camel_to_kebab, _format_css_value, _merge_margin, _merge_padding


def test_camel_to_kebab_basic():
    assert _camel_to_kebab("fontSize") == "font-size"
    assert _camel_to_kebab("backgroundColor") == "background-color"


def test_format_css_value_unit_handling():
    assert _format_css_value("fontSize", 14) == "14px"
    assert _format_css_value("zIndex", 3) == "3"
    assert _format_css_value("opacity", 0) == "0"


def test_format_css_value_numeric_string_handling():
    assert _format_css_value("lineHeight", "24") == "24px"
    assert _format_css_value("zIndex", "24") == "24"


def test_merge_padding_compacts_to_shorthand():
    styles = {
        "paddingTop": 8,
        "paddingRight": 12,
        "paddingBottom": 8,
        "paddingLeft": 12,
    }

    _merge_padding(styles)

    assert styles["padding"] == "8px 12px"
    assert "paddingTop" not in styles
    assert "paddingRight" not in styles
    assert "paddingBottom" not in styles
    assert "paddingLeft" not in styles


def test_merge_margin_all_sides_equal_uses_single_value():
    styles = {
        "marginTop": 8,
        "marginRight": 8,
        "marginBottom": 8,
        "marginLeft": 8,
    }

    _merge_margin(styles)

    assert styles["margin"] == "8px"
    assert "marginTop" not in styles
    assert "marginRight" not in styles
    assert "marginBottom" not in styles
    assert "marginLeft" not in styles


def test_merge_margin_paired_axes_use_two_value_shorthand():
    styles = {
        "marginTop": 1,
        "marginRight": 2,
        "marginBottom": 1,
        "marginLeft": 2,
    }

    _merge_margin(styles)

    assert styles["margin"] == "1px 2px"
    assert "marginTop" not in styles
    assert "marginRight" not in styles
    assert "marginBottom" not in styles
    assert "marginLeft" not in styles


def test_merge_margin_distinct_sides_use_four_value_shorthand():
    styles = {
        "marginTop": 1,
        "marginRight": 2,
        "marginBottom": 3,
        "marginLeft": 4,
    }

    _merge_margin(styles)

    assert styles["margin"] == "1px 2px 3px 4px"
    assert "marginTop" not in styles
    assert "marginRight" not in styles
    assert "marginBottom" not in styles
    assert "marginLeft" not in styles


def test_merge_margin_all_zero_omits_margin_and_drops_sides():
    styles = {
        "marginTop": 0,
        "marginRight": 0,
        "marginBottom": 0,
        "marginLeft": 0,
    }

    _merge_margin(styles)

    assert "margin" not in styles
    assert "marginTop" not in styles
    assert "marginRight" not in styles
    assert "marginBottom" not in styles
    assert "marginLeft" not in styles
    assert styles == {}


@pytest.mark.parametrize(
    ("styles", "expected"),
    [
        ({"marginLeft": 4}, "0px 0px 0px 4px"),
        ({"marginTop": 8}, "8px 0px 0px 0px"),
        ({"marginRight": 5}, "0px 5px 0px 0px"),
        ({"marginBottom": 6}, "0px 0px 6px 0px"),
    ],
)
def test_merge_margin_partial_sides_treat_missing_as_zero(styles, expected):
    styles = dict(styles)

    _merge_margin(styles)

    assert styles["margin"] == expected
    assert "marginTop" not in styles
    assert "marginRight" not in styles
    assert "marginBottom" not in styles
    assert "marginLeft" not in styles


def test_merge_margin_empty_dict_unchanged():
    styles = {}

    _merge_margin(styles)

    assert styles == {}
