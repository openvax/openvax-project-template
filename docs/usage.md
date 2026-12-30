# Counting lines

Use the [example file in the quick start](../README.md#try-the-example) or
[the test fixture](../tests/data/trees.txt). Each occurrence counts, including duplicates.
Leading and trailing whitespace does not contribute to length.

| Python | Command line | Result for the fixture |
| --- | --- | --- |
| `count_lines(lines)` | `openvax-project-template count trees.txt` | `3` |
| `count_lines(lines, min_length=0)` | `openvax-project-template count trees.txt --min-length 0` | `4` |
| `count_lines(lines, min_length=4)` | `openvax-project-template count trees.txt --min-length 4 --json` | `{"count": 1}` |

The function consumes the iterable once. Open a fresh stream for each call. A negative
minimum raises `ValueError`. The command exits with status 2 for an invalid minimum, an
unreadable file or invalid UTF-8 and sends the explanation to stderr. A successful
`--json` invocation writes a single object to stdout.

## Shell completion

The development extra includes argcomplete. In Bash, enable completion in the current shell.

```bash
eval "$(register-python-argcomplete openvax-project-template)"
```

Type `openvax-project-template count --mi` and press Tab to complete `--min-length`.
