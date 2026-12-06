# Add a `Duration` parameter type

The repository at `/app` is the Click library. Add a new parameter type,
`click.Duration`, that converts human-readable durations into an integer
number of seconds. It must work as `type=click.Duration()` for options and
arguments.

## Behavior

- A plain number means seconds: `"45"` -> `45`.
- Supported units are `s`, `m`, `h` and `d` (`m` = 60, `h` = 3600,
  `d` = 86400 seconds).
- Units are case-insensitive: `"2h"` and `"2H"` are equal.
- Optional whitespace between the number and the unit is allowed: `"2 h"`.
- Decimal numbers are allowed, and any fractional second is truncated:
  `"1.5m"` -> `90`.
- Invalid input raises `click.BadParameter` (so a command line exits with
  code 2 and a usage error). Invalid means: no number (`"abc"`, `"m"`),
  a negative number (`"-1s"`), or an unknown unit (`"5x"`, `"1w"`).
- The type's `name` attribute is `"duration"`.
- `Duration` must be importable as `click.Duration` and `click.types.Duration`.

## Example

    @click.command()
    @click.option("--wait", type=click.Duration())
    def cli(wait):
        click.echo(wait)

    # --wait 2m  prints 120

Existing Click behavior must not change.