import click
from click.testing import CliRunner


def test_int_range_describe():
    assert click.IntRange()._describe_range() == ""
    assert click.IntRange(0, 10)._describe_range() == "0<=x<=10"


def test_float_range_describe():
    assert click.FloatRange()._describe_range() == ""
    assert click.FloatRange(min=1.5)._describe_range() == "x>=1.5"


def test_range_repr():
    assert repr(click.IntRange()) == "<IntRange>"
    assert repr(click.IntRange(clamp=True)) == "<IntRange clamped>"
    assert repr(click.IntRange(0, 10)) == "<IntRange 0<=x<=10>"
    assert repr(click.IntRange(max=5, clamp=True)) == "<IntRange x<=5 clamped>"


def test_unbounded_range_help_has_no_none():
    @click.command()
    @click.option("--n", type=click.IntRange(), help="A number.")
    def cli(n):
        click.echo(str(n))

    result = CliRunner().invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "None" not in result.output
    assert "A number." in result.output


def test_bounded_range_error_message_unchanged():
    assert click.IntRange()._describe_range() == ""

    @click.command()
    @click.option("--n", type=click.IntRange(0, 5))
    def cli(n):
        click.echo(str(n))

    ok = CliRunner().invoke(cli, ["--n", "3"])
    assert ok.exit_code == 0
    bad = CliRunner().invoke(cli, ["--n", "7"])
    assert bad.exit_code == 2
    assert "7 is not in the range 0<=x<=5." in bad.output