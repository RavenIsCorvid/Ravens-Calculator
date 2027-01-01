import pytest

from complicated_calculator import EquationEngine


@pytest.mark.parametrize(
    ("expr", "expected"),
    [
        ("0", 0),
        ("3.5 + 2.5", 6.0),
        ("100 - 40 - 15", 45),
        ("120 / 6 / 2", 10),
        ("2 + 3 * 4 - 6 / 2", 11),
        ("(5)", 5),
        ("(2 + 3) * (4 + 5)", 45),
        ("((1 + 2) * (3 + (4 - 1)))", 18),
        ("[2 + {3 * (4 + 1)}]", 17),
        ("2^3 ^2", 512),
        ("2 3", 23),
        (".2+.2", 0.4)
    ]
)
def test_basic_calculator_ops(expr, expected):
    assert EquationEngine.evaluate(expr) == expected


@pytest.mark.parametrize(
    "expr",
    [
        "-5",
        "+5",
        "-(3 + 2)",
        "5 * -2",
        "--5",
        "-(-5)",
        "10 + -3 * 2",
    ],
)
def test_unary_currently_rejected_cleanly(expr):
    with pytest.raises(TypeError, match="Incorrect syntax"):
        EquationEngine.evaluate(expr)


@pytest.mark.parametrize(
    ("expr", "exc"),
    [
        ("1 / 0", ValueError),
        ("1 + * 2", TypeError),
        ("(1 + 2", TypeError),
        ("1 + 2)", TypeError),
        ("", ValueError),
        ("()+4", TypeError)
    ]
)
def test_syntax_and_runtime_errors(expr, exc):
    with pytest.raises(exc):
        EquationEngine.evaluate(expr)