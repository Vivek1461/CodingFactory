# Add a `Port` parameter type

The repository at `/app` is the Click library. Add a new parameter type,
`click.Port`, that converts a TCP port number given as text into an integer.
It must work as `type=click.Port()` for options and arguments.

## Behavior

- A valid port is a whole number from 1 to 65535: `"8080"` -> `8080`.
- The boundaries are valid: `"1"` -> `1`, `"65535"` -> `65535`.
- Surrounding whitespace is ignored: `" 80 "` -> `80`.
- Anything outside the range is invalid: `"0"`, `"65536"`, `"-1"`.
- Anything that is not a plain whole number is invalid: `"abc"`, `""`,
  `"80.5"`.
- Invalid input raises `click.BadParameter` (so a command line exits with
  code 2 and a usage error).
- The type's `name` attribute is `"port"`.
- `Port` must be importable as `click.Port` and `click.types.Port`.

## Example

    @click.command()
    @click.option("--port", type=click.Port())
    def cli(port):
        click.echo(port)

    # --port 8080  prints 8080

Existing Click behavior must not change.