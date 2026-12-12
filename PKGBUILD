pkgname=strata-engine-git
pkgver=0.2.21.r0.gd46f5f2
pkgrel=1
pkgdesc='Run Qwen3.8-Flash-Next (125B MoE) on one consumer NVIDIA GPU plus system RAM, with a local OpenAI/Anthropic-compatible API (git version)'
arch=('x86_64')
url='https://github.com/Niko1221/Strata'
# Strata and the ggml code it builds on are MIT. data/experimental-speed-projection is under the
# Qwen Community License, and every model you download has its own license (see the project's docs).
license=('MIT')
depends=(
  'cuda>=13'            # libcudart and libcublas 13 (the engine is built against CUDA 13)
  'nvidia-utils>=580'   # nvidia-smi and a driver new enough for CUDA 13
  'gcc-libs'
  'python'
  'python-numpy'
  'python-jinja'
  'python-regex'
  'python-yaml'
  'python-tqdm'
  'python-requests'
  'python-pillow'
  'python-psutil'
)
makedepends=('git' 'cmake' 'ninja' 'gcc' 'python')
optdepends=(
  'cmake: recompile the engine when your GPU is outside the architectures built here'
  'ninja: recompile the engine when your GPU is outside the architectures built here'
  'gcc: recompile the engine when your GPU is outside the architectures built here'
  'nodejs: run npx-based MCP servers from the web chat'
)
provides=('strata-engine')
conflicts=('strata-engine')
options=('!lto' '!debug')

# CUDA architectures compiled into the engine, as a fat binary. Default is upstream's Docker set:
# RTX 20 (75), A-series (80), RTX 30 (86), RTX 40 (89), RTX 50 (120).
# Alphanumeric variants are accepted by CMake (e.g. 120a for Blackwell), and the BUILD.json
# generator below extracts the leading digits for its metadata.
# Narrow it to your card for a much faster build: _cuda_archs=89 makepkg -si
: "${_cuda_archs:=75;80;86;89;120}"

# Also build strata-vision, the image encoder (adds 10-20 minutes). Skip it: _build_vision=0 makepkg -si
: "${_build_vision:=1}"

source=("Strata::git+https://github.com/Niko1221/Strata.git")
sha256sums=('SKIP')

pkgver() {
  cd Strata
  git describe --long --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd Strata
}

build() {
  export PATH="/opt/cuda/bin:$PATH"
  local _nvcc=/opt/cuda/bin/nvcc
  local _jobs=$(( $(nproc) / 2 ))
  (( _jobs < 2 )) && _jobs=2   # nvcc is memory hungry, so use half the cores like upstream's setup.py

  # Upstream's own build uses CMake defaults: ggml adds -march=native and Strata adds per-file
  # AVX2/AVX-512 flags. Arch's -march=x86-64 and -Werror=format-security would fight with that.
  unset CFLAGS CXXFLAGS CPPFLAGS LDFLAGS

  # If nvcc rejects the host compiler, point CMake at a supported one: CUDAHOSTCXX=/usr/bin/g++-NN
  cmake -S Strata/engine -B build-engine -G Ninja -Wno-dev \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_CUDA_COMPILER="$_nvcc" \
    -DCMAKE_CUDA_ARCHITECTURES="$_cuda_archs" \
    -DSTRATA_ENABLE_CUDA=ON \
    -DSTRATA_BUILD_TESTS=OFF
  cmake --build build-engine --target strata -j "$_jobs"

  if [[ $_build_vision == 1 ]]; then
    # Since 0.2.16 the vision tower is Strata's own (no llama.cpp/mtmd/ggml linked in).
    cmake -S Strata/terminal/tools/vision -B build-vision -G Ninja -Wno-dev \
      -DCMAKE_BUILD_TYPE=Release \
      -DCMAKE_CUDA_COMPILER="$_nvcc" \
      -DCMAKE_CUDA_ARCHITECTURES="$_cuda_archs" \
      -DSTRATA_VISION_CUDA=ON
    cmake --build build-vision --target strata-vision -j "$_jobs"
  fi
}

package() {
  local _share="$pkgdir/usr/share/strata"
  local _engine="$pkgdir/usr/lib/strata/engine"
  install -d "$_share" "$_engine" "$pkgdir/usr/bin"

  # --- the read-only application tree -------------------------------------------------------------
  cd "$srcdir/Strata/terminal"
  cp -a serve tools data ref crates strata_cli strata_control integrations "$_share/"
  install -Dm755 bin/strata "$_share/bin/strata"
  install -Dm644 -t "$_share" setup.py strata.py requirements*.txt

  # benchmark prompt suite, when present in the terminal tree
  if [ -d bench ]; then
    install -d "$_share/bench"
    cp -a bench/. "$_share/bench/"
  fi

  # left by running from the checkout
  find "$_share" -name __pycache__ -prune -exec rm -rf {} + 2>/dev/null || true

  # --- the compiled engine ------------------------------------------------------------------------
  install -Dm755 "$srcdir/build-engine/strata" "$_engine/strata"
  if [[ $_build_vision == 1 ]]; then
    install -Dm755 "$srcdir/build-vision/bin/strata-vision" "$_engine/strata-vision"
  fi

  # BUILD.json is how setup.py decides an engine is current ("source": "local" plus a hash of the
  # sources it was built from), so it computes the hash with upstream's own functions.
  cd "$srcdir/Strata/terminal"
  PYTHONDONTWRITEBYTECODE=1 python - "$_cuda_archs" "$_build_vision" "$_engine/BUILD.json" <<'PYEOF'
import json, re, sys
sys.path.insert(0, ".")
import setup

# Accept alphanumeric CMake architectures (e.g. "120a") and keep the numeric part for metadata.
archs = [
    int(m.group(1))
    for a in sys.argv[1].replace(",", ";").split(";")
    if (m := re.match(r"^(\d+)", a.strip()))
]
vision = sys.argv[2] == "1"
meta = {
    "source": "local",
    "version": setup.source_version(),
    "archs": archs,
    "vision": "gpu" if vision else "none",
    "cuda_dirs": ["/opt/cuda/bin", "/opt/cuda/lib64"],
    "src": setup.source_hash(setup.ENGINE_SOURCES),
    "vision_src": setup.source_hash(setup.VISION_SOURCES) if vision else None,
}
with open(sys.argv[3], "w") as f:
    json.dump(meta, f, indent=1)
PYEOF
  echo "$pkgver-$pkgrel" > "$_share/PKG_VERSION"

  # --- launcher -----------------------------------------------------------------------------------
  # Upstream's setup.py writes models, configs, logs and build folders next to itself, so it cannot
  # run from /usr. The launcher builds a small per-user folder of symlinks to the installed files
  # and runs setup.py from there. Python packages come from pacman, so setup.py's pip step is a no-op.
  cat > "$pkgdir/usr/bin/strata" <<'EOF'
#!/bin/bash
# Launcher for the strata-engine-git package.
#   strata                 first run: pick a model and install it; later runs: start the server
#   strata --setup         install another model or change settings
#   strata --help          every option (the same ones as upstream's ./setup.sh)
#   strata chat            terminal chat with a running server
#   strata bench run       the standard benchmark (docs/BENCHMARK_PROTOCOL.md); add --url
#                          http://127.0.0.1:8080 to measure a server that is already running
#   strata quick-bench     the quick speed check (upstream's ./bench.sh); add --url the same way
# Benchmark results go to app/bench/results.
# Files live in ${STRATA_HOME:-~/.local/share/strata}; model files go to Strata-data next to app/
# (about 70-120 GB, change it with --data-dir).
set -e

share=/usr/share/strata
lib=/usr/lib/strata
home="${STRATA_HOME:-${XDG_DATA_HOME:-$HOME/.local/share}/strata}"
app="$home/app"
stamp="$(cat "$share/PKG_VERSION")"

if [ "$(cat "$app/.pkg-version" 2>/dev/null)" != "$stamp" ]; then
  mkdir -p "$app/engine"
  for f in setup.py strata.py requirements.txt; do
    cp -f "$share/$f" "$app/$f"
  done
  for d in serve tools data ref crates strata_cli strata_control bin integrations; do
    if [ -e "$share/$d" ]; then ln -sfn "$share/$d" "$app/$d"; fi
  done
  cp -f "$lib/engine/BUILD.json" "$app/engine/BUILD.json"
  for b in strata strata-vision; do
    if [ -e "$lib/engine/$b" ]; then ln -sf "$lib/engine/$b" "$app/engine/$b"; fi
  done
  # benchmark: prompts are read-only in share, results go to the per-user app folder
  mkdir -p "$app/bench/results"
  if [ -d "$share/bench/prompts" ] && [ ! -e "$app/bench/prompts" ]; then
    ln -sfn "$share/bench/prompts" "$app/bench/prompts"
  fi
  echo "$stamp" > "$app/.pkg-version"
  echo "strata: set up $app" >&2
  echo "strata: model files go to $home/Strata-data (use --data-dir to put them elsewhere)" >&2
fi

cd "$app"

# if the engine ever has to be recompiled, use the CUDA from pacman
if [ -z "$STRATA_NVCC" ] && [ -x /opt/cuda/bin/nvcc ]; then
  export STRATA_NVCC=/opt/cuda/bin/nvcc
fi

if [ "${1:-}" = chat ]; then
  shift
  exec python3 strata.py chat "$@"
fi

if [ "${1:-}" = bench ]; then
  shift
  exec python3 strata.py bench "$@"
fi

if [ "${1:-}" = quick-bench ]; then
  shift
  exec python3 tools/strata_bench.py "$@"
fi

exec python3 -c '
import sys
sys.path.insert(0, ".")
import setup
setup.pip_install = lambda *args, **kwargs: None   # Python packages come from pacman
sys.argv[0] = "strata"
try:
    sys.exit(setup.main())
except KeyboardInterrupt:
    setup.say("\nstopped.")
    sys.exit(1)
' "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/strata"

  # --- licenses and docs --------------------------------------------------------------------------
  cd "$srcdir/Strata"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 engine/third_party/ggml/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.ggml"

  install -Dm644 README.md -t "$pkgdir/usr/share/doc/strata"
  for doc in docs/*.md; do
    [[ "$(basename "$doc")" == "README.md" ]] && continue
    install -Dm644 "$doc" -t "$pkgdir/usr/share/doc/strata"
  done
}