# basalt-inference-git

Arch package for <https://github.com/jesdga95/basalt>, tracking `main`.

```
PKGBUILD
.SRCINFO
basalt-inference.service       systemd user unit for the headless server
basalt-inference.install       hook that only prints how to enable it
LICENSE                        0BSD, for the packaging
```

Written by an LLM: Qwen3.8 Flash Next (`Qwen3.8-FN-UD-IQ3_XXS`) running on basalt, the very engine
this package builds, with a human driving, reviewing and running every build.

## Naming

`basalt` is taken in AUR by unrelated software: `aur/basalt` and `aur/basalt-bin` (a TUI for Obsidian)
both own `/usr/bin/basalt`. So the package and its `PATH` commands are qualified — upstream docs'
`basalt serve` is here `basalt-inference serve`.

| on PATH | runs |
| --- | --- |
| `basalt-inference` | `/usr/lib/basalt/bin/basalt` |
| `basalt-inference-probe` | `/usr/lib/basalt/bin/basalt-probe` |
| `basalt-inference-bench` | `/usr/lib/basalt/bin/basalt-bench` |
| `basalt-inference-vision` | `/usr/lib/basalt/bin/basalt-vision` |

Inside `/usr/lib/basalt/bin/` the files keep upstream's names, because that is the name they are found
under: probe and bench start the `basalt` sitting beside themselves.

## Build

```sh
makepkg -si                                       # installs dependencies as needed
BASALT_JOBS=2 makepkg -si                         # if the CUDA compile thrashes RAM: peak nvcc memory scales with -j
BASALT_MODELS='qwen35;qwen35moe' makepkg -si      # only the models you run
BASALT_DEBUG=1 makepkg -si                        # -g, plus a separate -debug package for file:line in gdb
${AUR_HELPER} -S basalt-inference-git             # or via an AUR helper
```

`makepkg` prints *"Package contains reference to $srcdir"* for `basalt`, `basalt-probe` and
`basalt-bench`. Those are compiled-in fallback paths, which the installed layout makes unreachable, plus
some `__FILE__`-style log strings.

### Models

`-DBASALT_MODELS` is required and has no default: without it `configure` stops. It is `all` here, set by
`_basalt_models` near the top of the `PKGBUILD` — edit that line, or override per build:

```sh
BASALT_MODELS='qwen35;qwen35moe' makepkg -si      # quoted for the shell, separated by semicolons
```

Available: `qwen4exp deepseek41 qwen35 qwen35moe hy4flash inkling2 ernie55 gemma4` — `cmake/models.cmake`
is authoritative, and prints the list in its error for a name it does not know. `all` is that list, not
an expanded copy of it, so a model added upstream is picked up without touching the package.

A model left out is not compiled, not linked and not registered, so dropping models is the cheapest way
to shorten the CUDA build: `qwen35` alone is 219 build steps where `all` is 503. What it costs is which
packs the engine loads — it refuses one it was not built for, and prints what the build does hold.

## Running the installed engine

```sh
mkdir -p ~/.config/basalt
nano ~/.config/basalt/basalt_config.json
basalt-inference serve --config ~/.config/basalt/basalt_config.json
```

`/usr/lib/basalt` is root-owned, so anything the engine writes has to be a path you own
(`--expert-profile-save`, `--shared-expert-arena`). `basalt-inference-bench --community`, which writes
`docs/community/benchmarks.json` in its own tree, is not available from the package.

### Example config

The machine this package was tested on: **16 GB of VRAM, 64 GB of RAM**. Put your own pack in `model`
— a path in the file counts from the file, so an absolute one is the safe form here.

```json
{
  "version": 2,
  "models": [{ "model": "/path/to/model.basalt", "gpu": "0", "max-context": 262144, "kv": "int8" }],
  "engine": { "resident-experts": true, "resident-budget-gib": 48, "ram-reserve-mib": 0, "vram-reserve-mib": 1024 },
  "server": { "host": "127.0.0.1", "port": 8080 }
}
```

`models` takes one entry per pack, `engine` applies to every model that accepts a key, and `server` is
shared. On a 16 GB card the weights do not fit, so the experts are held in RAM (`resident-experts`) while
`kv` and `max-context` keep the cache down to what the card has left; the two RAM numbers are what
*The RAM floors* is about. The rest is a starting point, not a tuning. `kv` in particular is per model —
a pack refuses a value that is not its own, and names the ones it takes.

- every setting, in a table: [configuration reference](https://github.com/jesdga95/basalt/blob/main/docs/configuration/index.md)
- more shapes — several models and the router, a second card, a low-VRAM card:
  [example configurations](https://github.com/jesdga95/basalt/blob/main/docs/configuration/examples.md)

### The RAM floors

The two `engine` keys above are the ones worth understanding on a machine with less VRAM than the model.

`ram-reserve-mib` is the RAM left free for the rest of the system (default 2048 MiB): the expert tiers
take what is above it, and the serve guard holds it there. `0` turns the guard off — requests then run as
far as the RAM goes, and the OS reclaims its page cache and swaps instead.

`resident-budget-gib` then caps the page-locked copy by hand. With the reserve at 0 nothing else holds the
tiers back, so this is the number that keeps the box livable: the pack it was set for wants 47.6 GiB of
experts, and 48 lets all of them in while the rest of the 64 GB stays the OS's.

Config keys are checked against the engine binary's own flag list, so a key the binary does not have
stops the start (`--some-flag is not an engine flag`) rather than being ignored.

### Headless: the systemd user service

`/usr/lib/systemd/user/basalt-inference.service` ships with the package; installing it enables nothing.
As your own user — a user unit lives in your own manager, so not with sudo:

```sh
systemctl --user start basalt-inference.service        # now, and nothing else: it does not come back
# or have it come up by itself:
systemctl --user enable --now basalt-inference.service # at every login of this user
loginctl enable-linger $USER                           # at boot, with no login at all
journalctl --user -u basalt-inference.service -f       # the server's log; the engine writes its own to
                                                       # ~/.cache/basalt/<hash>/engine.log
```

The unit's only argument is `--config`: model, GPU, port and engine flags come from
`~/.config/basalt/basalt_config.json`, so one file describes the server either way. It gives the load
15 minutes (`TimeoutStartSec=900` — a default 90 s start would kill a load that was going to work),
restarts on failure, and `stop` sends SIGTERM, the server's own shutdown path (it tells the engine to
quit; if the supervisor dies first, the engine's lifeline kills it). Change it with
`systemctl --user edit basalt-inference.service`: a drop-in survives upgrades, the shipped file does not.

## What the package does

- Binaries → `/usr/lib/basalt/bin/{basalt,basalt-bench,basalt-probe,basalt-vision}`, symlinked into
  `/usr/bin` under the qualified names above. Upstream has no `install()` rules; it puts them in the
  source tree's `bin/`.
- `serve/`, `tools/`, `data/` → `/usr/lib/basalt/`, next to `bin/`. `basalt serve` finds that tree by
  walking up from its own executable, chdirs there, runs `python3 -m serve.server`, and the engine reads
  `data/profiles/*.prof` — it refuses to serve a pack whose profile it cannot find.
- `basalt-probe` and `basalt-bench` resolve the same way: the engine is the `basalt` **beside the running
  program**, and the fixtures are `<root>/data/bench` two levels above it — `/usr/lib/basalt` either way,
  reached through `/proc/self/exe`, so a `PATH` symlink to `bin/` is enough. They fall back to their
  compiled-in build tree only when those are missing, which is why the files have to be laid down as
  above. `basalt-bench` also looks for `basalt-device`, which upstream builds but this package does not
  ship; bench checks for it and skips that measurement without it.
- `basalt-inference.service` → `/usr/lib/systemd/user/`. The install hook only prints how to enable it.
- Python deps come from [extra]; `requirements.txt` pins are ignored.
- `cuda` is a runtime dep (`libcudart/libcublas/libcublasLt`); the driver is left to you.
- `ffmpeg` is an **optional** runtime dep: video input dlopens `libavformat` / `libavcodec` / `libavutil`
  / `libswscale` at run time, nothing is linked against them, and installing it later needs no rebuild.
  Arch's `ffmpeg` is release 9 and has NVDEC, so frames decode on the GPU. Without it the server runs
  with video off and says why in its log.

Nothing about that layout is compiled in, so the layout *is* the configuration: `bin/basalt` next to
`serve/` and `data/`, and `data/bench` under `/usr/lib/basalt`. Rearrange the packaging and nothing fails
at build time — `serve`, probe and bench simply stop finding their files at run time.

## When a build breaks

| symptom | what to do |
| --- | --- |
| `configure` stops: `BASALT_MODELS is not set` | the argument is missing — see *Models* |
| `configure` stops on an unknown model name | a name in `_basalt_models` went away upstream; the error prints the current list |
| `configure` stops with `Failed to find nvcc` | the toolkit is not where `build()` looks: `CUDAToolkit_ROOT=/path makepkg -si` |
| `basalt-probe: the engine binary … does not exist` | `bin/basalt` is not sitting beside it in `/usr/lib/basalt/bin` — see *What the package does* |
| `basalt serve` starts and loads nothing | `serve/`, `tools/` or `data/` is not next to `bin/` under `/usr/lib/basalt` |

To see what upstream wants without compiling anything:

```sh
export PATH=/opt/cuda/bin:$PATH
cmake -S src/basalt -B /tmp/cfg -G Ninja -DCMAKE_CUDA_ARCHITECTURES=120 -DBUILD_TESTING=OFF \
      -DBASALT_MODELS=all
src/basalt/bin/basalt-probe --help | rg fixtures      # the path it actually resolves to
```
