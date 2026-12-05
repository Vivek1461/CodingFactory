# Add a `Percentage` parameter type

The repository at `/app` is the Click library. Add a new parameter type,
`click.Percentage`, that converts percentages into a float fraction. It must
work as `type=click.Percentage()` for options and arguments.

## Behavior

- A value ending in `%` is a percentage: `"50%"` -> `0.5`, `"100%"` -> `1.0`.
- A plain number without `%` is already a fraction: `"0.25"` -> `0.25`.
- Optional whitespace before the `%` is allowed: `"50 %"` -> `0.5`.
- Decimal numbers are allowed: `"12.5%"` -> `0.125`.
- The valid range is 0 to 1 after conversion. Values outside it (`"150%"`,
  `"-5%"`, `"2"`) are invalid.
- Other invalid input (`"abc"`, `"%"`, `"5x%"`) is also invalid.
- Invalid input raises `click.BadParameter` (so a command line exits with
  code 2 and a usage error).
- The type's `name` attribute is `"percentage"`.
- `Percentage` must be importable as `click.Percentage` and
  `click.types.Percentage`.

## Example

    @click.command()
    @click.option("--ratio", type=click.Percentage())
    def cli(ratio):
        click.echo(ratio)

    # --ratio 50%  prints 0.5

Existing Click behavior must not change.