import click
import pytest
from click.testing import CliRunner


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("a,b,c", ["a", "b", "c"]),
        ("a, b ,c", ["a", "b", "c"]),
        ("a,,b", ["a", "b"]),
        ("a", ["a"]),
        (" a ", ["a"]),
        ("a,b,", ["a", "b"]),
    ],
)
def test_commalist_converts(text, expected):
    assert click.CommaList().convert(text, None, None) == expected


@pytest.mark.parametrize("text", ["", "   ", ",", " , "])
def test_commalist_invalid_raises(text):
    with pytest.raises(click.BadParameter):
        click.CommaList().convert(text, None, None)


def test_commalist_name_and_exports():
    assert click.CommaList().name == "commalist"
    assert click.types.CommaList is click.CommaList


def test_commalist_as_option():
    @click.command()
    @click.option("--items", type=click.CommaList())
    def cli(items):
        click.echo(str(items))

    result = CliRunner().invoke(cli, ["--items", "a, b,c"])
    assert result.exit_code == 0
    assert result.output.strip() == "['a', 'b', 'c']"


def test_commalist_option_rejects_bad_value():
    @click.command()
    @click.option("--items", type=click.CommaList())
    def cli(items):
        click.echo(str(items))

    result = CliRunner().invoke(cli, ["--items", ","])
    assert result.exit_code == 2