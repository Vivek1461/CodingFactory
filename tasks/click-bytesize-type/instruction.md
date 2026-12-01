# Add a `ByteSize` parameter type

The repository at `/app` is the Click library. Add a new parameter type,
`click.ByteSize`, that converts human-readable sizes into an integer number
of bytes. It must work as `type=click.ByteSize()` for options and arguments.

## Behavior

- A plain number means bytes: `"512"` -> `512`.
- Supported units are `B`, `KB`, `MB` and `GB`, using 1024-based multiples
  (`KB` = 1024, `MB` = 1024**2, `GB` = 1024**3).
- Units are case-insensitive: `"2mb"` and `"2MB"` are equal.
- Optional whitespace between the number and the unit is allowed: `"2 MB"`.
- Decimal numbers are allowed, and any fractional byte is truncated:
  `"1.5KB"` -> `1536`.
- Invalid input raises `click.BadParameter` (so a command line exits with
  code 2 and a usage error). Invalid means: no number (`"abc"`, `"KB"`),
  a negative number (`"-1KB"`), or an unknown unit (`"5XB"`).
- The type's `name` attribute is `"bytesize"`.
- `ByteSize` must be importable as `click.ByteSize` and `click.types.ByteSize`.

## Example

    @click.command()
    @click.option("--limit", type=click.ByteSize())
    def cli(limit):
        click.echo(limit)

    # --limit 2KB  prints 2048

Existing Click behavior must not change.