import click
import pytest
from click.testing import CliRunner


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("a=b", ("a", "b")),
        ("a=b=c", ("a", "b=c")),
        (" a = b ", ("a", "b")),
        ("a=", ("a", "")),
        ("k=hello world", ("k", "hello world")),
    ],
)
def test_keyvalue_converts(text, expected):
    assert click.KeyValue().convert(text, None, None) == expected


@pytest.mark.parametrize("text", ["ab", "", "=b", " =b", "   "])
def test_keyvalue_invalid_raises(text):
    with pytest.raises(click.BadParameter):
        click.KeyValue().convert(text, None, None)


def test_keyvalue_name_and_exports():
    assert click.KeyValue().name == "keyvalue"
    assert click.types.KeyValue is click.KeyValue


def test_keyvalue_as_option():
    @click.command()
    @click.option("--pair", type=click.KeyValue())
    def cli(pair):
        click.echo(str(pair))

    result = CliRunner().invoke(cli, ["--pair", "a=b"])
    assert result.exit_code == 0
    assert result.output.strip() == "('a', 'b')"


def test_keyvalue_option_rejects_bad_value():
    @click.command()
    @click.option("--pair", type=click.KeyValue())
    def cli(pair):
        click.echo(str(pair))

    result = CliRunner().invoke(cli, ["--pair", "ab"])
    assert result.exit_code == 2