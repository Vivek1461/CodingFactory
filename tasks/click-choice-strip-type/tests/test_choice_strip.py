import click
import pytest
from click.testing import CliRunner


@pytest.mark.parametrize(
    ("text", "expected"),
    [(" red ", "red"), ("red\n", "red"), ("\tgreen  ", "green")],
)
def test_choice_strips_whitespace(text, expected):
    choice = click.Choice(["red", "green"])
    assert choice.convert(expected, None, None) == expected
    assert choice.convert(text, None, None) == expected


def test_choice_strip_case_insensitive():
    choice = click.Choice(["red", "green"], case_sensitive=False)
    assert choice.convert("RED", None, None) == "red"
    assert choice.convert("  RED", None, None) == "red"


def test_choice_with_whitespace_choice_keeps_exact_match():
    choice = click.Choice([" a ", "b"])
    assert choice.convert(" a ", None, None) == " a "
    assert choice.convert(" b ", None, None) == "b"


def test_choice_strip_still_rejects_unknown():
    choice = click.Choice(["red", "green"])
    assert choice.convert(" red ", None, None) == "red"
    for text in (" blue ", "   "):
        with pytest.raises(click.BadParameter):
            choice.convert(text, None, None)


def test_choice_strip_as_option():
    @click.command()
    @click.option("--color", type=click.Choice(["red", "green"]))
    def cli(color):
        click.echo(color)

    result = CliRunner().invoke(cli, ["--color", " red "])
    assert result.exit_code == 0
    assert result.output.strip() == "red"


def test_choice_strip_option_rejects_bad_value():
    @click.command()
    @click.option("--color", type=click.Choice(["red", "green"]))
    def cli(color):
        click.echo(color)

    ok = CliRunner().invoke(cli, ["--color", " green "])
    assert ok.exit_code == 0
    bad = CliRunner().invoke(cli, ["--color", " blue "])
    assert bad.exit_code == 2