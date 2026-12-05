import click
import pytest
from click.testing import CliRunner


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("50%", 0.5),
        ("100%", 1.0),
        ("0%", 0.0),
        ("0.25", 0.25),
        ("1", 1.0),
        ("50 %", 0.5),
        ("12.5%", 0.125),
    ],
)
def test_percentage_converts(text, expected):
    assert click.Percentage().convert(text, None, None) == pytest.approx(expected)


@pytest.mark.parametrize("text", ["abc", "%", "150%", "-5%", "2", "5x%"])
def test_percentage_invalid_raises(text):
    with pytest.raises(click.BadParameter):
        click.Percentage().convert(text, None, None)


def test_percentage_name_and_exports():
    assert click.Percentage().name == "percentage"
    assert click.types.Percentage is click.Percentage


def test_percentage_as_option():
    @click.command()
    @click.option("--ratio", type=click.Percentage())
    def cli(ratio):
        click.echo(str(ratio))

    result = CliRunner().invoke(cli, ["--ratio", "50%"])
    assert result.exit_code == 0
    assert result.output.strip() == "0.5"


def test_percentage_option_rejects_bad_value():
    @click.command()
    @click.option("--ratio", type=click.Percentage())
    def cli(ratio):
        click.echo(str(ratio))

    result = CliRunner().invoke(cli, ["--ratio", "150%"])
    assert result.exit_code == 2