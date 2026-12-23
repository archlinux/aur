pkgname=basalt-ada-inference
pkgver=0.10.0.ada.2
pkgrel=3
pkgdesc="Local inference engine optimized for NVIDIA Ada Lovelace (sm_89)"
arch=(x86_64)
url="https://github.com/KurrynDev13/Basalt-Ada"
license=(MIT)
depends=("cuda" "python")
makedepends=("cmake" "ninja" "uv")
optdepends=("ffmpeg: video input")
conflicts=("basalt" "basalt-bin" "basalt-ada-inference-git" "basalt-inference" "basalt-inference-git")
provides=("basalt" "basalt-bench" "basalt-vision" "basalt-device")

source=("basalt-ada-inference-0.10.0.ada.2.tar.gz::https://github.com/KurrynDev13/Basalt-Ada/archive/refs/tags/v0.10.0-ada.2.tar.gz")
noextract=("basalt-ada-inference-0.10.0.ada.2.tar.gz")
sha256sums=('63ef5fe1dab2fd799a67972b14537b71c3187b3e67abb587fb064adcaafdff4b')

prepare() {
# Fetch source archive
rm -rf "$srcdir/basalt-ada-inference"
mkdir -p "$srcdir/basalt-ada-inference"
tar -xf "$srcdir/basalt-ada-inference-0.10.0.ada.2.tar.gz" -C "$srcdir/basalt-ada-inference" --strip-components=1
}

build() {
# Build Basalt-Ada
cd "$srcdir/basalt-ada-inference"
# The commit stamp runs `git rev-parse`; stop it at $srcdir so a release tarball does
# not pick up the packaging repository above it.
export GIT_CEILING_DIRECTORIES="$srcdir"
# AUR helpers run makepkg through sudo, whose env_reset drops CUDA_PATH and /opt/cuda/bin,
# and CMake only searches /usr/local/cuda; name the Arch toolkit explicitly.
local cuda_root="${CUDAToolkit_ROOT:-${CUDA_PATH:-/opt/cuda}}"
export CUDAToolkit_ROOT="$cuda_root"
export PATH="$cuda_root/bin:$PATH"
# Passed explicitly because a reused build/ keeps its cached CMAKE_CXX_FLAGS. No
# python_env target: package() builds the venv at the installed location.
cmake -S . -B "build" -G Ninja \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=/usr \
  -DCMAKE_CXX_FLAGS="$CXXFLAGS" \
  -DCMAKE_CUDA_COMPILER="$cuda_root/bin/nvcc" \
  -DBASALT_MODELS="${BASALT_MODELS:-all}" \
  -DBASALT_PYTHON_ENV=OFF \
  -DCMAKE_CUDA_ARCHITECTURES=89 \
  -DCMAKE_SKIP_RPATH=ON \
  -DBUILD_TESTING=OFF \
  -DWERROR=OFF
# peak nvcc memory scales with the job count: BASALT_JOBS=4 makepkg -si
cmake --build "build" -- -k 0 -j "${BASALT_JOBS:-$(nproc)}"
}

package() {
# Install Basalt-Ada
cd "$srcdir/basalt-ada-inference"
# Upstream has no install() rules: the executables land in the source tree's bin/.
install -d "$pkgdir/usr/bin"
for b in basalt basalt-bench basalt-vision basalt-device; do
  install -Dm755 "bin/$b" "$pkgdir/usr/lib/basalt-ada/bin/$b"
  ln -sfn "/usr/lib/basalt-ada/bin/$b" "$pkgdir/usr/bin/basalt${b#basalt}"
done

# serve/ (the Python server), tools/ (on its sys.path), data/ (profiles, draft vocab, bench fixtures)
for d in serve tools data; do
  cp -a "$d" "$pkgdir/usr/lib/basalt-ada/"
done
find "$pkgdir/usr/lib/basalt-ada" -name __pycache__ -type d -prune -exec rm -rf {} +

# The server's Python environment, matching upstream's release archive shape: a .venv
# beside the tree holding exactly the packages uv.lock pins. `basalt serve` finds it as
# its interpreter and `basalt doctor` checks it against the shipped uv.lock. uv is
# build-time only. A Python minor bump orphans site-packages under lib/pythonX.Y, so
# rebuild after one.
install -Dm644 pyproject.toml "$pkgdir/usr/lib/basalt-ada/pyproject.toml"
install -m644 uv.lock "$pkgdir/usr/lib/basalt-ada/uv.lock"
UV_PROJECT_ENVIRONMENT="$pkgdir/usr/lib/basalt-ada/.venv" \
  uv sync --locked --project "$srcdir/basalt-ada-inference" --python /usr/bin/python3 --python-preference only-system
# Venv helper scripts bake the build-time path into their shebangs and VIRTUAL_ENV
# lines; point them at the installed location (bin/python is a symlink).
find "$pkgdir/usr/lib/basalt-ada/.venv/bin" -type f -exec sed -i "s|$pkgdir/|/usr/lib/basalt-ada/|g" {} +

install -Dm644 LICENSE "$pkgdir/usr/share/licenses/basalt-ada-inference/LICENSE"
install -m644 THIRD_PARTY_LICENSES "$pkgdir/usr/lib/basalt-ada/THIRD_PARTY_LICENSES"

# systemd --user reads units from here too, so enabling it is the only step left to the operator.
install -d "$pkgdir/usr/lib/systemd/user"
cat > "$pkgdir/usr/lib/systemd/user/basalt-ada-inference.service" <<'EOF'
[Unit]
Description=Basalt-Ada inference engine (headless OpenAI-compatible server)
Documentation=https://github.com/KurrynDev13/Basalt-Ada

[Service]
Type=exec
ExecStart=/usr/bin/basalt serve --config %h/.config/basalt-ada/basalt_config.json
WorkingDirectory=%h

# serve replaces itself with .venv/bin/python running the server, which forks the engine
# as its child: one foreground tree, no daemonising and no pid file. SIGTERM is the
# server's own shutdown path. Large model loads are I/O bound, so allow a slow start.
TimeoutStartSec=900
TimeoutStopSec=120

Restart=on-failure
RestartSec=15

# The runtime tree is root-owned; keep Python bytecode caches writable.
Environment=PYTHONPYCACHEPREFIX=%h/.cache/basalt-ada/pycache
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=default.target
EOF
}