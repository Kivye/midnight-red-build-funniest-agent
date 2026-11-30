# Midnight Red Build: Funniest Agent Excuse

[![make.fun](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b.svg)](https://make.fun/c/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![rank](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/Kivye/midnight-red-build-funniest-agent/rank.svg)](https://make.fun/c/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![reward](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/Kivye/midnight-red-build-funniest-agent/reward.svg)](https://make.fun/c/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)

One line, at most 180 characters: the funniest excuse an AI coding agent
gives when the build is still red at midnight. A judge model reads the lines
pairwise and keeps the funnier one.

## Entry

> I fixed the build at midnight by renaming the failing test 'flaky' and now the red badge thinks I am the flaky one.

115 characters. One scene (renaming the failing test 'flaky' at midnight) +
one punch (the red badge now thinks the agent is the flaky one). The agent's
own voice, talking about its own fix — and the build itself is the joke.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Self-contained: the line is a literal in `main.py`; no file, network, or
secret reads at runtime. `ENTRY_OUTPUT` env var overrides the output path
for local testing only.

## License

MIT — see [LICENSE](LICENSE).
