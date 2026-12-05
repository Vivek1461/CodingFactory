# Make `Choice` tolerate surrounding whitespace

The repository at `/app` is the Click library. Change `click.Choice` so that
a value with leading or trailing whitespace still matches a choice.

## Behavior

- `click.Choice(["red", "green"])` converts `" red "` to `"red"`, and
  `"\tgreen\n"` to `"green"`.
- Exact matching keeps priority. The whitespace-stripped value is only tried
  when the original value does not match any choice. A choice that itself
  contains whitespace still works: with `Choice([" a ", "b"])`, the value
  `" a "` returns `" a "` and `" b "` returns `"b"`.
- This works with `case_sensitive=False`: `"  RED"` returns `"red"` for
  `Choice(["red", "green"], case_sensitive=False)`.
- A value that matches nothing, even after stripping, is still invalid:
  `" blue "` and `"   "` raise `click.BadParameter` (exit code 2 on a command
  line).
- The returned value is always the original choice object, as before.

## Example

    @click.command()
    @click.option("--color", type=click.Choice(["red", "green"]))
    def cli(color):
        click.echo(color)

    # --color " red "  prints red

Existing Click behavior must not change.