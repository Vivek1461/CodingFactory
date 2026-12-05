import click
import pytest
from click.testing import CliRunner


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("45", 45),
        ("0", 0),
        ("30s", 30),
        ("5m", 300),
        ("2H", 7200),
        ("1d", 86400),
        ("2 h", 7200),
        ("1.5m", 90),
        ("1.9s", 1),
    ],
)
def test_duration_converts(text, expected):
    assert click.Duration().convert(text, None, None) == expected


@pytest.mark.parametrize("text", ["abc", "-1s", "5x", "m", "1w"])
def test_duration_invalid_raises(text):
    with pytest.raises(click.BadParameter):
        click.Duration().convert(text, None, None)


def test_duration_name_and_exports():
    assert click.Duration().name == "duration"
    assert click.types.Duration is click.Duration


def test_duration_as_option():
    @click.command()
    @click.option("--wait", type=click.Duration())
    def cli(wait):
        click.echo(str(wait))

    result = CliRunner().invoke(cli, ["--wait", "2m"])
    assert result.exit_code == 0
    assert result.output.strip() == "120"


def test_duration_option_rejects_bad_value():
    @click.command()
    @click.option("--wait", type=click.Duration())
    def cli(wait):
        click.echo(str(wait))

    result = CliRunner().invoke(cli, ["--wait", "5x"])
    assert result.exit_code == 2