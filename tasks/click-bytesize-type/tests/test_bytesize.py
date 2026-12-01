import click
import pytest
from click.testing import CliRunner


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("512", 512),
        ("0", 0),
        ("10B", 10),
        ("1KB", 1024),
        ("2mb", 2 * 1024**2),
        ("1GB", 1024**3),
        ("2 MB", 2 * 1024**2),
        ("1.5KB", 1536),
    ],
)
def test_bytesize_converts(text, expected):
    assert click.ByteSize().convert(text, None, None) == expected


@pytest.mark.parametrize("text", ["abc", "-1KB", "5XB", "KB"])
def test_bytesize_invalid_raises(text):
    with pytest.raises(click.BadParameter):
        click.ByteSize().convert(text, None, None)


def test_bytesize_name_and_exports():
    assert click.ByteSize().name == "bytesize"
    assert click.types.ByteSize is click.ByteSize


def test_bytesize_as_option():
    @click.command()
    @click.option("--limit", type=click.ByteSize())
    def cli(limit):
        click.echo(str(limit))

    result = CliRunner().invoke(cli, ["--limit", "2KB"])
    assert result.exit_code == 0
    assert result.output.strip() == "2048"


def test_bytesize_option_rejects_bad_value():
    @click.command()
    @click.option("--limit", type=click.ByteSize())
    def cli(limit):
        click.echo(str(limit))

    result = CliRunner().invoke(cli, ["--limit", "5XB"])
    assert result.exit_code == 2