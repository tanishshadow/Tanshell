# Tan Shell

Tan Shell is a small, work in progress command line shell written in Python. It is an educational project: it gives a glimpse of the command interpreter layer that helps people talk to an operating system, but it is not an operating system or a replacement for a production shell.

> **Status:** In progress. The current implementation covers a small set of commands and redirection cases. It is not POSIX compliant, and many expected shell features are not implemented yet.

## What works today

- Interactive prompt with command name completion from builtins and executables on `PATH`
- Press `Tab` to complete a command name. Completion waits until `Tab` is pressed instead of appearing while typing.
- Builtins: `echo`, `exit`, `pwd`, `type`, and `cd`
- Launching programs found on `PATH`
- `type` identifies builtins and executables found on `PATH`
- `cd ~` changes to the home directory, and `cd <directory>` changes to an existing directory
- Basic stdout redirection (`>`, `>>`) and stderr redirection (`2>`, `2>>`)
- Command tokenization using Python's `shlex`
- A separate system status utility: `python -m app.system_info`

## Known limitations

This is an early learning project. In particular, it does not yet implement a full shell grammar, pipes, environment variable expansion, command chaining, job control, or the full set of POSIX builtins. `shlex` provides basic tokenization, but shell-specific quoting, escaping, and expansions are not fully implemented. Redirection handling is intentionally basic. Some command behavior and error handling still need work.

The system status utility is a standalone Python module; its commands are not built into the interactive shell.

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/)

The project declares its runtime dependency in `pyproject.toml`; `uv run` installs it into the project environment when needed.

## Run

From the repository directory:

```sh
./your_program.sh
```

On Windows, run the equivalent command through a POSIX-compatible shell, or use:

```powershell
uv run --project . -m app.main
```

Try a few commands:

```text
$ pwd
$ echo Tan systems online
$ type cd
$ cd ..
$ python --version
$ exit
```

## System status utility

The companion module reports basic host and runtime information without changing system settings:

```sh
uv run --project . -m app.system_info
```

Think of it as a tiny, read-only status console for the machine hosting the shell. It reports the platform, Python version, current directory, and number of executable files found in `PATH`.

## Development

The entry point is `app/main.py`. The shell is being built incrementally so its behavior and feature set may change as new stages are completed.

