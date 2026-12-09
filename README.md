<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="docs/public/logo-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/public/logo.svg">
  <img src="docs/public/logo.svg" alt="FLAP logo: a brushed command prompt, a chevron and a cursor" width="320">
</picture>

#### *Command lines for Fortran, from three options to git-style commands*

### **F**ortran command **L**ine **A**rguments **P**arser

> Describe your command line once, in pure Fortran 2018: FLAP parses it, reads the environment and the configuration
> files, checks every value, writes the help, the errors, the man page and the shell completions, and tells scripts and
> AI agents how to call your program.

[![Version](https://img.shields.io/github/v/release/szaghi/FLAP?label=version)](https://github.com/szaghi/FLAP/releases)
[![CI](https://github.com/szaghi/FLAP/actions/workflows/ci.yml/badge.svg)](https://github.com/szaghi/FLAP/actions/workflows/ci.yml)
[![Matrix](https://github.com/szaghi/FLAP/actions/workflows/matrix.yml/badge.svg)](https://github.com/szaghi/FLAP/actions/workflows/matrix.yml)
[![Fortran](https://img.shields.io/badge/Fortran-modern-734f96?logo=fortran&logoColor=white)](https://fortran-lang.org/)
[![License: GPL v3](https://img.shields.io/badge/license-GPL%20v3-blue)](LICENSE.gpl3.md)
[![License: BSD-2](https://img.shields.io/badge/license-BSD--2--Clause-blue)](LICENSE.bsd-2.md)
[![License: BSD-3](https://img.shields.io/badge/license-BSD--3--Clause-blue)](LICENSE.bsd-3.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE.mit.md)

<div>
<table>
<tr>
<td><b>🧩 Every kind of argument</b><br><sub>Options with abbreviations, positionals, flags and <code>--x/--no-x</code> pairs, counters (<code>-vvv</code>), repeatable options, optional values, inline <code>--opt=value</code>, hidden arguments; one <code>get</code> for every integer and real kind, logicals and strings, lists into allocatable arrays, <code>KEY=VALUE</code> maps. <a href="https://szaghi.github.io/FLAP/guide/arguments">Defining arguments</a> · <a href="https://szaghi.github.io/FLAP/guide/parsing">Parsing &amp; getting values</a></sub></td>
<td><b>✅ Validation built in</b><br><sub>Required options, choices, numeric ranges with open bounds or clamping, path checks (exists, readable, writable), mutually exclusive sets, deprecation warnings: declared in the definition, checked for you. <a href="https://szaghi.github.io/FLAP/guide/advanced#numeric-ranges">Ranges</a> · <a href="https://szaghi.github.io/FLAP/guide/advanced#path-checks">Paths</a> · <a href="https://szaghi.github.io/FLAP/guide/advanced#mutually-exclusive-sets">Exclusive sets</a></sub></td>
</tr>
<tr>
<td><b>💬 Errors that help</b><br><sub><code>switch "--tiems" is unknown! Did you mean "--times"?</code> Suggestions, a hint line, the usage after an error, a named constant for every code, and your own errors printed in the same style. <a href="https://szaghi.github.io/FLAP/guide/errors">Errors</a></sub></td>
<td><b>🔀 Commands</b><br><sub>git-style commands, each with its options and its help; aliases, option sets shared between commands, mutually exclusive commands, several commands on one command line. <a href="https://szaghi.github.io/FLAP/guide/subcommands">Subcommands</a></sub></td>
</tr>
<tr>
<td><b>🌱 Values from everywhere</b><br><sub>Command line, environment variables (named or generated from a prefix), INI configuration files and defaults, in a fixed precedence; the source of every value reported, for reproducible runs. <a href="https://szaghi.github.io/FLAP/guide/advanced#value-sources">Value sources</a> · <a href="https://szaghi.github.io/FLAP/guide/advanced#configuration-files">Configuration files</a></sub></td>
<td><b>📄 Help, man page, completion</b><br><sub>The help and the usage are generated from the definitions, with colours, examples and an epilog; <code>--man</code> and <code>--markdown</code> save the same content as a man page and a Markdown file; completion scripts for bash, zsh, fish and PowerShell, printed or installed by the program itself. <a href="https://szaghi.github.io/FLAP/guide/output">Output formats</a> · <a href="https://szaghi.github.io/FLAP/guide/output#shell-completion">Shell completion</a></sub></td>
</tr>
<tr>
<td><b>🧪 Testable command lines</b><br><sub>Parse a string instead of the real command line, parse again, get statuses back instead of stops, send the messages to the units you choose: your CLI can be unit tested. <a href="https://szaghi.github.io/FLAP/manual/tutorial/08-testing">Testing</a></sub></td>
<td><b>🙋 Interactive menus</b><br><sub>An opt-in module asks for what is missing: single or multiple choice, defaults, yes/no questions, retries; it never blocks a batch job. <a href="https://szaghi.github.io/FLAP/guide/menu">Interactive menus</a></sub></td>
</tr>
<tr>
<td><b>🤖 Ready for scripts and agents</b><br><sub>Declared value types, a JSON description (<code>--schema</code>), a validate-only mode (<code>--check</code>), <code>--dry-run</code>, JSON errors with exit statuses that say what to change, an agent skill generated from the definitions, and a JSON manifest of every run, the same bytes for the same inputs, sensitive values masked. <a href="https://szaghi.github.io/FLAP/manual/tutorial/10-agents">Calling it from other programs</a> · <a href="https://szaghi.github.io/FLAP/guide/machine#run-manifest">Run manifest</a></sub></td>
<td><b>🛠️ Standard Fortran, any build</b><br><sub>Fortran 2018, tested with gfortran 16, nvfortran and Intel ifx; built with FoBiS, fpm, CMake or Make. Two small dependencies, fetched for you. <a href="https://szaghi.github.io/FLAP/guide/install">Installation</a></sub></td>
</tr>
</table>
</div>

<table>
<tr>
<td width="33%"><a href="https://szaghi.github.io/FLAP/#quick-start"><img src="docs/examples/images/quickstart.svg" alt="a terminal session of the Quick start program: its help, some runs, a typo and an out-of-range value"></a><br><sub><b>Quick start</b>: the program below, its help, its runs and its errors, all written by FLAP</sub></td>
<td width="33%"><a href="https://szaghi.github.io/FLAP/manual/tutorial/07-shipping"><img src="docs/examples/images/heat_7-help.svg" alt="the help of the heat solver of the tutorial: options with their defaults and choices, a command, the completion and man page options, examples"></a><br><sub><b>Grows with your program</b>: the help of the tutorial's solver, generated from its definitions</sub></td>
<td width="33%"><a href="https://szaghi.github.io/FLAP/manual/tutorial/10-agents"><img src="docs/examples/images/agents.svg" alt="a terminal session of a FLAP program answering another program: its JSON description, a rejected command line, a JSON error, an exit status and a dry run"></a><br><sub><b>Ready for other programs</b>: the JSON description, a JSON error and a dry run that a script or an agent reads</sub></td>
</tr>
</table>

**[Full documentation](https://szaghi.github.io/FLAP/)**: [start](https://szaghi.github.io/FLAP/guide/) · [tutorial](https://szaghi.github.io/FLAP/manual/tutorial/01-first-cli) · [cookbook](https://szaghi.github.io/FLAP/manual/cookbook) · [reference](https://szaghi.github.io/FLAP/guide/features) · [API](https://szaghi.github.io/FLAP/api/)

</div>

---

## Quick start

```bash
git clone https://github.com/szaghi/FLAP && cd FLAP
fobis fetch                                                 # PENF and FACE
fobis build --mode static-gnu                               # static/libflap.a, its modules in static/mod
fobis build --mode tests-gnu && bash scripts/run_tests.sh   # the test programs, in exe/
```

or install the latest release in one line (into `~/.local`, usable through pkg-config; the
[installation page](https://szaghi.github.io/FLAP/guide/install#one-line-install) has its options: build system, compiler, prefix):

```bash
curl -fsSL https://github.com/szaghi/FLAP/releases/latest/download/install.sh | bash
```

as a FoBiS dependency, in the `fobos` of your project (then `fobis fetch && fobis build`):

```ini
[dependencies]
deps_dir = src/third_party
PENF     = https://github.com/szaghi/PENF :: branch=master   # FLAP's own dependencies:
FACE     = https://github.com/szaghi/FACE :: branch=master   # fobis fetch is not transitive
FLAP     = https://github.com/szaghi/FLAP :: branch=master
```

or as an fpm dependency, in your `fpm.toml`:

```toml
[dependencies]
FLAP = { git = "https://github.com/szaghi/FLAP", branch = "master" }
```

Four steps: initialise, define, parse, get. This is the whole program of the first image above:

```fortran
program greet
!< Quick start: a positional, a ranged integer, a choice read from the environment too, a flag.
use flap
implicit none
type(command_line_interface) :: cli
character(32)                :: name, lang, hello
integer                      :: times, i, error
logical                      :: shout

call cli%init(progname='greet', version='v1.0', description='Greet someone, in a few languages', &
              error_color='red', error_style='bold_on')
call cli%add(positional=.true., position=1, help='Who to greet', required=.true., metavar='NAME')
call cli%add(switch='--times', switch_ab='-t', help='How many times', def='1', min='1', max='5', metavar='N', &
             help_color='cyan', help_style='bold_on')
call cli%add(switch='--lang', help='Language', def='en', choices='en,it,fr', envvar='GREET_LANG', metavar='LANG', &
             help_color='cyan', help_style='bold_on')
call cli%add(switch='--shout', help='Say it louder', act='store_true', def='.false.', &
             help_color='cyan', help_style='bold_on')
call cli%parse(error=error)                 ! prints the help, the version or the error by itself
if (error /= 0) stop 1, quiet=.true.
call cli%get(position=1, val=name, error=error)       ; if (error /= 0) stop 1, quiet=.true.
call cli%get(switch='--times', val=times, error=error) ; if (error /= 0) stop 1, quiet=.true.
call cli%get(switch='--lang', val=lang, error=error)   ; if (error /= 0) stop 1, quiet=.true.
call cli%get(switch='--shout', val=shout, error=error) ; if (error /= 0) stop 1, quiet=.true.

select case(trim(lang))
case('it') ; hello = 'Ciao'
case('fr') ; hello = 'Salut'
case default ; hello = 'Hello'
endselect
do i = 1, times
  print '(A)', trim(hello)//' '//trim(name)//merge('!', '.', shout)
enddo
endprogram greet
```

A typed positional, a ranged integer, a choice that can also come from `GREET_LANG`, a flag, a coloured `--help`,
`--version`, and errors that say what to fix:

```console
$ greet World --times 3 --shout
Hello World!
Hello World!
Hello World!
```

The [tutorial](https://szaghi.github.io/FLAP/manual/tutorial/01-first-cli) builds a complete program step by step; the
[cookbook](https://szaghi.github.io/FLAP/manual/cookbook) has short recipes; the [reference](https://szaghi.github.io/FLAP/guide/features) maps every
feature to its page. Every feature has a compiled, runnable example in [`docs/examples/src`](docs/examples/src), shown
with its real output in the documentation.

## Authors

**[Stefano Zaghi](https://github.com/szaghi)**
> *Chief Yak Shaver & Serial Library Resurrector* — taught FLAP to answer `--tiems` with "Did you mean `--times`?", having typed it first

Contributions are welcome: see the [Contributing](https://szaghi.github.io/FLAP/guide/contributing) page.

## License

FLAP is available under your choice of license:

| License | SPDX | File |
|---|---|---|
| GNU General Public License v3 | `GPL-3.0-or-later` | [LICENSE.gpl3.md](LICENSE.gpl3.md) |
| BSD 2-Clause | `BSD-2-Clause` | [LICENSE.bsd-2.md](LICENSE.bsd-2.md) |
| BSD 3-Clause | `BSD-3-Clause` | [LICENSE.bsd-3.md](LICENSE.bsd-3.md) |
| MIT | `MIT` | [LICENSE.mit.md](LICENSE.mit.md) |

© [Stefano Zaghi](https://github.com/szaghi)
