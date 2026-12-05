# Add a `CommaList` parameter type

The repository at `/app` is the Click library. Add a new parameter type,
`click.CommaList`, that converts comma separated text into a list of strings.
It must work as `type=click.CommaList()` for options and arguments.

## Behavior

- `"a,b,c"` -> `["a", "b", "c"]`.
- Whitespace around each item is removed: `"a, b ,c"` -> `["a", "b", "c"]`.
- Empty items are dropped: `"a,,b"` -> `["a", "b"]` and `"a,b,"` -> `["a", "b"]`.
- A single item is a list of one: `"a"` -> `["a"]`.
- If no items are left, the input is invalid: `""`, `"   "`, `","` and
  `" , "` raise `click.BadParameter` (so a command line exits with code 2 and
  a usage error).
- The result is always a new `list` of `str`.
- The type's `name` attribute is `"commalist"`.
- `CommaList` must be importable as `click.CommaList` and
  `click.types.CommaList`.

## Example

    @click.command()
    @click.option("--items", type=click.CommaList())
    def cli(items):
        click.echo(items)

    # --items "a, b,c"  prints ['a', 'b', 'c']

Existing Click behavior must not change.