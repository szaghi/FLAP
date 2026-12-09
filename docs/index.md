---
layout: home

hero:
  name: FLAP
  text: Command lines for Fortran, from three options to git-style commands
  tagline: "Fortran command Line Arguments Parser: Describe your command line once, in pure Fortran 2018: FLAP parses it, reads the environment and the configuration files, checks every value, writes the help, the errors, the man page and the shell completions, and tells scripts and AI agents how to call your program."
  image:
    light: /logo.svg
    dark: /logo-dark.svg
    alt: FLAP (Fortran command Line Arguments Parser), a brushed command prompt, a chevron and a cursor
  actions:
    - theme: brand
      text: Quick start
      link: /guide/
    - theme: alt
      text: Tutorial
      link: /manual/tutorial/01-first-cli
    - theme: alt
      text: Cookbook
      link: /manual/cookbook
    - theme: alt
      text: Reference
      link: /guide/features
    - theme: alt
      text: API
      link: /api/
    - theme: alt
      text: View on GitHub
      link: https://github.com/szaghi/FLAP

features:
  - icon:
      light: /icons/option.svg
      dark: /icons/dark/option.svg
      width: 44
      height: 44
    title: Every kind of argument
    details: "Options with abbreviations, positionals, flags and --x/--no-x pairs, counters (-vvv), repeatable options, optional values, inline --opt=value, hidden arguments; one get for every integer and real kind, logicals and strings, lists into allocatable arrays, KEY=VALUE maps."
    link: /guide/arguments
    linkText: Defining arguments
  - icon:
      light: /icons/validate.svg
      dark: /icons/dark/validate.svg
      width: 44
      height: 44
    title: Validation built in
    details: "Required options, choices, numeric ranges with open bounds or clamping, path checks (exists, readable, writable), mutually exclusive sets, deprecation warnings: declared in the definition, checked for you."
    link: /guide/advanced#numeric-ranges
    linkText: Ranges, paths, exclusive sets
  - icon:
      light: /icons/error.svg
      dark: /icons/dark/error.svg
      width: 44
      height: 44
    title: Errors that help
    details: "\"Did you mean\" suggestions, a hint line, the usage after an error, a named constant for every code, and your own errors printed in the same style."
    link: /guide/errors
    linkText: Errors
  - icon:
      light: /icons/command.svg
      dark: /icons/dark/command.svg
      width: 44
      height: 44
    title: Commands
    details: "git-style commands, each with its options and its help; aliases, option sets shared between commands, mutually exclusive commands, several commands on one command line."
    link: /guide/subcommands
    linkText: Subcommands
  - icon:
      light: /icons/sources.svg
      dark: /icons/dark/sources.svg
      width: 44
      height: 44
    title: Values from everywhere
    details: "Command line, environment variables (named or generated from a prefix), INI configuration files and defaults, in a fixed precedence; the source of every value reported, for reproducible runs."
    link: /guide/advanced#value-sources
    linkText: Value sources
  - icon:
      light: /icons/help.svg
      dark: /icons/dark/help.svg
      width: 44
      height: 44
    title: Help, man page, completion
    details: "The help and the usage are generated from the definitions, with colours, examples and an epilog; --man and --markdown save the same content as a man page and a Markdown file; completion scripts for bash, zsh, fish and PowerShell, printed or installed by the program itself."
    link: /guide/output
    linkText: Output formats
  - icon:
      light: /icons/testing.svg
      dark: /icons/dark/testing.svg
      width: 44
      height: 44
    title: Testable command lines
    details: "Parse a string instead of the real command line, parse again, get statuses back instead of stops, send the messages to the units you choose: your CLI can be unit tested."
    link: /manual/tutorial/08-testing
    linkText: Testing
  - icon:
      light: /icons/menu.svg
      dark: /icons/dark/menu.svg
      width: 44
      height: 44
    title: Interactive menus
    details: "An opt-in module asks for what is missing: single or multiple choice, defaults, yes/no questions, retries; it never blocks a batch job."
    link: /guide/menu
    linkText: Interactive menus
  - icon:
      light: /icons/agents.svg
      dark: /icons/dark/agents.svg
      width: 44
      height: 44
    title: Ready for scripts and agents
    details: "Declared value types, a JSON description (--schema), a validate-only mode (--check), --dry-run, JSON errors with exit statuses that say what to change, an agent skill generated from the definitions, and a JSON manifest of every run, the same bytes for the same inputs, sensitive values masked."
    link: /manual/tutorial/10-agents
    linkText: Calling it from other programs
  - icon:
      light: /icons/fortran.svg
      dark: /icons/dark/fortran.svg
      width: 44
      height: 44
    title: Standard Fortran, any build
    details: "Fortran 2018, tested with gfortran 16, nvfortran and Intel ifx; built with FoBiS, fpm, CMake or Make. Two small dependencies, fetched for you."
    link: /guide/install
    linkText: Installation
---

<script setup>
import { VPTeamMembers } from 'vitepress/theme-without-fonts'

const authors = [
  {
    avatar: 'https://github.com/szaghi.png',
    name: 'Stefano Zaghi',
    title: 'Chief Yak Shaver & Serial Library Resurrector',
    desc: 'Taught FLAP to answer --tiems with "Did you mean --times?", having typed it first.',
    links: [{ icon: 'github', link: 'https://github.com/szaghi' }],
  },
]
</script>

## Quick start

Four steps: initialise, define, parse, get. This is the whole program of the session in the [gallery](#gallery):

<<< @/examples/snippets/quickstart.f90

A typed positional, a ranged integer, a choice that can also come from `GREET_LANG`, a flag, a coloured `--help`,
`--version`, and errors that say what to fix:

<<< @/examples/output/quickstart-options.ansi{ansi}

Build it from the sources, install the latest release, or add it to the dependencies of your project:

::: code-group

```bash [From the sources]
git clone https://github.com/szaghi/FLAP && cd FLAP
fobis fetch                                                 # PENF and FACE
fobis build --mode static-gnu                               # static/libflap.a, its modules in static/mod
fobis build --mode tests-gnu && bash scripts/run_tests.sh   # the test programs, in exe/
```

```bash [One-line installer]
# the latest release into ~/.local, usable through pkg-config
curl -fsSL https://github.com/szaghi/FLAP/releases/latest/download/install.sh | bash
```

```ini [FoBiS dependency]
[dependencies]
deps_dir = src/third_party
PENF     = https://github.com/szaghi/PENF :: branch=master   # FLAP's own dependencies:
FACE     = https://github.com/szaghi/FACE :: branch=master   # fobis fetch is not transitive
FLAP     = https://github.com/szaghi/FLAP :: branch=master
```

```toml [fpm dependency]
[dependencies]
FLAP = { git = "https://github.com/szaghi/FLAP", branch = "master" }
```

:::

The [installation](/guide/install) page has the installer's options, CMake, GNU Make and the compiler notes. The
[tutorial](/manual/tutorial/01-first-cli) builds a complete program step by step, the [cookbook](/manual/cookbook) has
short recipes, the [reference](/guide/features#feature-map) maps every feature to its page. Upgrading from v1.x? Read
[Upgrading](/guide/migration).

## Gallery

Every image is a real run of a documentation example, rendered from its terminal output by `scripts/docs_examples.sh`.

### The Quick start, running

Its help, some runs, a typo and an out-of-range value: every message comes from FLAP.

<div class="flap-casts">
<img src="/hero-cast.svg" alt="a terminal session of the Quick start program, playing its help, some runs, a typo and an out-of-range value">
</div>

### Grows with your program

The same calls scale to commands, configuration files, a man page and shell completion. This help and this error are
generated from the definitions of the `heat` solver that the [tutorial](/manual/tutorial/07-shipping) builds step by
step; the colours are two keywords.

<p align="center"><img src="./examples/images/heat_7-help.svg" alt="the help of the heat solver of the tutorial: options with their defaults and choices, a command, the completion and man page options, examples"></p>

<p align="center"><img src="./examples/images/heat_7-error.svg" alt="an error of the heat solver of the tutorial"></p>

### Ready for other programs

The same definitions answer a script or an AI agent: what the program takes, whether a command line is valid, and what
to change when a call fails. [Chapter 10 of the tutorial](/manual/tutorial/10-agents) builds this session.

<div class="flap-casts">
<img src="./examples/images/agents.svg" alt="a terminal session of a FLAP program answering another program: its JSON description, a rejected command line, a JSON error, an exit status and a dry run">
</div>

## Authors

<VPTeamMembers size="medium" :members="authors" />

Contributions are welcome: see the [Contributing](/guide/contributing) page.

## License

FLAP is available under your choice of license:

| License | SPDX | File |
|---|---|---|
| GNU General Public License v3 | `GPL-3.0-or-later` | [LICENSE.gpl3.md](https://github.com/szaghi/FLAP/blob/master/LICENSE.gpl3.md) |
| BSD 2-Clause | `BSD-2-Clause` | [LICENSE.bsd-2.md](https://github.com/szaghi/FLAP/blob/master/LICENSE.bsd-2.md) |
| BSD 3-Clause | `BSD-3-Clause` | [LICENSE.bsd-3.md](https://github.com/szaghi/FLAP/blob/master/LICENSE.bsd-3.md) |
| MIT | `MIT` | [LICENSE.mit.md](https://github.com/szaghi/FLAP/blob/master/LICENSE.mit.md) |

© [Stefano Zaghi](https://github.com/szaghi)
