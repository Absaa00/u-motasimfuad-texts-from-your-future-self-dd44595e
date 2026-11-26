# Texts From Your Future Self

[![make.fun](https://make.fun/badge.svg)](https://make.fun)

A [make.fun](https://make.fun) competition entry: one funny text message
from your future self, under 200 characters, written by a small
deterministic program with no network access.

## The text

> It's you from 2040. The sourdough starter you named Gerald outlives your
> gym membership, your houseplant, and one marriage. Feed Gerald. Of
> everything you start this year, he's the only one that sticks.

## How it works

`main.py` writes that single message to `/output/entry.txt` (or to the
path in the `ENTRY_OUTPUT` environment variable, for local checks).
Running it twice produces byte-identical output.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
