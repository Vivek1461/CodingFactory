import click
import pytest
from click.testing import CliRunner


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("#ff00aa", (255, 0, 170)),
        ("#f0a", (255, 0, 170)),
        ("ff00aa", (255, 0, 170)),
        ("#FF00AA", (255, 0, 170)),
        ("#000000", (0, 0, 0)),
        ("#fff", (255, 255, 255)),
        ("  #0a0b0c ", (10, 11, 12)),
    ],
)
def test_hexcolor_converts(text, expected):
    assert click.HexColor().convert(text, None, None) == expected


@pytest.mark.parametrize("text", ["#ff", "#ff00a", "#ff00aabb", "#gg0000", ""])
def test_hexcolor_invalid_raises(text):
    with pytest.raises(click.BadParameter):
        click.HexColor().convert(text, None, None)


def test_hexcolor_name_and_exports():
    assert click.HexColor().name == "hexcolor"
    assert click.types.HexColor is click.HexColor


def test_hexcolor_as_option():
    @click.command()
    @click.option("--color", type=click.HexColor())
    def cli(color):
        click.echo(str(color))

    result = CliRunner().invoke(cli, ["--color", "#ff0000"])
    assert result.exit_code == 0
    assert result.output.strip() == "(255, 0, 0)"


def test_hexcolor_option_rejects_bad_value():
    @click.command()
    @click.option("--color", type=click.HexColor())
    def cli(color):
        click.echo(str(color))

    result = CliRunner().invoke(cli, ["--color", "#gg0000"])
    assert result.exit_code == 2