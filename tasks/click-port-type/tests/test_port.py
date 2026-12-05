import click
import pytest
from click.testing import CliRunner


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("8080", 8080),
        ("1", 1),
        ("65535", 65535),
        ("80", 80),
        (" 80 ", 80),
    ],
)
def test_port_converts(text, expected):
    assert click.Port().convert(text, None, None) == expected


@pytest.mark.parametrize("text", ["0", "65536", "-1", "abc", "", "80.5"])
def test_port_invalid_raises(text):
    with pytest.raises(click.BadParameter):
        click.Port().convert(text, None, None)


def test_port_name_and_exports():
    assert click.Port().name == "port"
    assert click.types.Port is click.Port


def test_port_as_option():
    @click.command()
    @click.option("--port", type=click.Port())
    def cli(port):
        click.echo(str(port))

    result = CliRunner().invoke(cli, ["--port", "8080"])
    assert result.exit_code == 0
    assert result.output.strip() == "8080"


def test_port_option_rejects_bad_value():
    @click.command()
    @click.option("--port", type=click.Port())
    def cli(port):
        click.echo(str(port))

    result = CliRunner().invoke(cli, ["--port", "65536"])
    assert result.exit_code == 2