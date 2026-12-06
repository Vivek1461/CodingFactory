# Add a `KeyValue` parameter type

The repository at `/app` is the Click library. Add a new parameter type,
`click.KeyValue`, that converts `key=value` text into a `(key, value)` tuple
of strings. It must work as `type=click.KeyValue()` for options and arguments.

## Behavior

- `"a=b"` -> `("a", "b")`.
- Only the first `=` splits the text, so the value may contain `=`:
  `"a=b=c"` -> `("a", "b=c")`.
- Whitespace around the key and around the value is removed:
  `" a = b "` -> `("a", "b")`. Whitespace inside the value is kept:
  `"k=hello world"` -> `("k", "hello world")`.
- An empty value is allowed: `"a="` -> `("a", "")`.
- Invalid input raises `click.BadParameter` (so a command line exits with
  code 2 and a usage error). Invalid means: no `=` (`"ab"`, `""`), or an empty
  key (`"=b"`, `" =b"`, `"   "`).
- The type's `name` attribute is `"keyvalue"`.
- `KeyValue` must be importable as `click.KeyValue` and `click.types.KeyValue`.

## Example

    @click.command()
    @click.option("--pair", type=click.KeyValue())
    def cli(pair):
        click.echo(pair)

    # --pair a=b  prints ('a', 'b')

Existing Click behavior must not change.