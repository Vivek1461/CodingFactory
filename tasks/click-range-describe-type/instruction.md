# Fix the description of an unbounded range

The repository at `/app` is the Click library. `click.IntRange()` and
`click.FloatRange()` created without `min` and `max` currently describe
themselves as `x<=None`. That text shows up in `--help` output and in `repr()`.
Fix it.

## Behavior

- When both `min` and `max` are `None`, `_describe_range()` returns an empty
  string `""`. This applies to `IntRange` and `FloatRange`.
- `repr()` leaves out the range part when it is empty:
  `repr(click.IntRange())` is `"<IntRange>"`, and
  `repr(click.IntRange(clamp=True))` is `"<IntRange clamped>"`.
- Bounded ranges keep their current text:
  `IntRange(0, 10)._describe_range()` is `"0<=x<=10"`,
  `FloatRange(min=1.5)._describe_range()` is `"x>=1.5"`,
  `repr(click.IntRange(0, 10))` is `"<IntRange 0<=x<=10>"` and
  `repr(click.IntRange(max=5, clamp=True))` is `"<IntRange x<=5 clamped>"`.
- The word `None` no longer appears in the `--help` output of an option that
  uses an unbounded `IntRange()`.
- Validation does not change: with `IntRange(0, 5)` the value `7` still fails
  with `7 is not in the range 0<=x<=5.` (exit code 2 on a command line).

## Example

    >>> import click
    >>> click.IntRange()._describe_range()
    ''
    >>> click.IntRange()
    <IntRange>

Existing Click behavior must not change.