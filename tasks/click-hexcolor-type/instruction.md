# Add a `HexColor` parameter type

The repository at `/app` is the Click library. Add a new parameter type,
`click.HexColor`, that converts hex color strings into an `(r, g, b)` tuple
of integers. It must work as `type=click.HexColor()` for options and arguments.

## Behavior

- A six digit color with a leading `#` is accepted: `"#ff00aa"` -> `(255, 0, 170)`.
- A three digit shorthand is expanded by doubling each digit:
  `"#f0a"` -> `(255, 0, 170)`.
- The leading `#` is optional: `"ff00aa"` -> `(255, 0, 170)`.
- Hex digits are case-insensitive: `"#FF00AA"` equals `"#ff00aa"`.
- Surrounding whitespace is ignored.
- Anything else is invalid: wrong length (`"#ff"`, `"#ff00a"`, `"#ff00aabb"`),
  non-hex characters (`"#gg0000"`), or an empty string.
- Invalid input raises `click.BadParameter` (so a command line exits with
  code 2 and a usage error).
- The type's `name` attribute is `"hexcolor"`.
- `HexColor` must be importable as `click.HexColor` and `click.types.HexColor`.

## Example

    @click.command()
    @click.option("--color", type=click.HexColor())
    def cli(color):
        click.echo(color)

    # --color "#ff0000"  prints (255, 0, 0)

Existing Click behavior must not change.