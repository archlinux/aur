# Maintainer: saber-nyan <saber-nyan@ya.ru>
# Written by an LLM: Qwen3.8-Flash-Next (Qwen3.8-FN-GSQ-RCO-IQ3_S) served by basalt itself - the
# engine this package builds - with a human driving, reviewing and running every build.
# Tracks upstream main of https://github.com/jesdga95/basalt.
# Named basalt-inference-git, not basalt: aur/basalt and aur/basalt-bin are unrelated software and
# both own /usr/bin/basalt.  The files under $_prefix keep upstream's own names.

# Models to build: "all", or a semicolon list from
#   qwen4exp deepseek41 qwen35 qwen35moe hy4flash inkling2 ernie55 gemma4
# Required by upstream - configure stops without it.  A model left out is not compiled, not linked and
# not registered, so this is the cheapest way to shorten the CUDA build; the engine then refuses packs
# of the models it was not built for.  Override per build without editing:
#   BASALT_MODELS='qwen35;qwen35moe' makepkg -si
# "all" is upstream's own list, not an expanded copy, so a model added upstream is picked up here too.
_basalt_models=all

# The installed runtime tree: bin/ beside serve/, tools/ and data/.  Everything finds it at run time by
# walking up from its own path, so this layout - not a compiled-in path - is what the package sets up.
_prefix=/usr/lib/basalt

pkgname=basalt-inference-git
pkgver=0.6.0.76.gf9b29ea36
pkgrel=1
pkgdesc='Local inference engine optimized for NVIDIA Blackwell (sm_120)'
arch=(x86_64)
url='https://github.com/jesdga95/basalt'
license=(MIT)
depends=(cuda python python-numpy python-jinja python-markupsafe
         python-regex python-yaml python-tqdm python-pillow python-psutil)
# Video input dlopens libav{format,codec,util} and libswscale at run time; nothing is linked against
# them, so installing ffmpeg later needs no rebuild.  Without it the server runs with video off.
optdepends=('ffmpeg: video input')
makedepends=(git cmake ninja)
# The hook only prints how to enable the unit: an install must not map tens of gigabytes and take a GPU
install=basalt-inference.install
source=("basalt::git+https://github.com/jesdga95/basalt.git#branch=main"
        basalt-inference.service)
sha256sums=('SKIP'
            '629c96b83a3cbd2b6aa75165c7e1c33d78a656e3c487f302d791e99b7fb88f7f')

# BASALT_DEBUG=1 makepkg -si builds with -g and splits off a -debug package (gdb reports file:line).
[[ -n ${BASALT_DEBUG:-} ]] && options=('debug' '!lto')

pkgver() {
  cd "$srcdir/basalt"
  git describe --tags --always --long | sed -e 's/^v//' -e 's/-/./g'
}

build() {
  cd "$srcdir/basalt"
  # Name the CUDA toolkit rather than inherit it: an AUR helper runs makepkg through sudo, whose
  # env_reset + secure_path drop CUDA_PATH and /opt/cuda/bin, while CMake searches /usr/local/cuda,
  # which Arch does not have - configure then fails in project() with "Failed to find nvcc".
  # An explicit CUDAToolkit_ROOT / CUDA_PATH still wins over the /opt/cuda default.
  local cuda_root="${CUDAToolkit_ROOT:-${CUDA_PATH:-/opt/cuda}}"
  local cuda_compiler=()
  [[ -x "$cuda_root/bin/nvcc" ]] && cuda_compiler=(-DCMAKE_CUDA_COMPILER="$cuda_root/bin/nvcc")
  export CUDAToolkit_ROOT="$cuda_root"
  export PATH="$cuda_root/bin:$PATH"
  local cudaflags=""
  # nvcc does not take CXXFLAGS, so -g for the .cu host code has to be passed through explicitly
  [[ -n ${BASALT_DEBUG:-} ]] && cudaflags="-Xcompiler=-g"
  [[ -n ${BASALT_JOBS:-} ]] && echo "basalt: building with ${BASALT_JOBS} jobs, CXXFLAGS=[$CXXFLAGS]" >&2
  # CXXFLAGS is passed explicitly, not only exported: a reused build/ keeps its cached CMAKE_CXX_FLAGS.
  # No RUNPATH into /opt/cuda: the cuda package ships /etc/ld.so.conf.d/cuda.conf (namcap flags it).
  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_CXX_FLAGS="$CXXFLAGS" \
    -DCMAKE_CUDA_FLAGS="$cudaflags" \
    -DBASALT_MODELS="${BASALT_MODELS:-$_basalt_models}" \
    -DCMAKE_CUDA_ARCHITECTURES=120 \
    ${cuda_compiler[@]+"${cuda_compiler[@]}"} \
    -DCMAKE_SKIP_RPATH=ON \
    -DBUILD_TESTING=OFF \
    -DWERROR=OFF
  # peak nvcc memory scales with the job count: BASALT_JOBS=2 makepkg -si  (default: nproc)
  cmake --build build -- -k 0 -j "${BASALT_JOBS:-$(nproc)}"
}

package() {
  cd "$srcdir/basalt"
  # Upstream has no install() rules: the binaries land in the source tree's bin/ and go in by hand.
  install -d "$pkgdir/usr/bin"
  for b in basalt basalt-bench basalt-probe basalt-vision; do
    install -Dm755 "bin/$b" "$pkgdir$_prefix/bin/$b"
    ln -sfn "$_prefix/bin/$b" "$pkgdir/usr/bin/basalt-inference${b#basalt}"
  done

  # serve/ (the Python server), tools/ (on its sys.path) and data/ (profiles, bench fixtures)
  for d in serve tools data; do
    cp -a "$d" "$pkgdir$_prefix/"
  done
  find "$pkgdir$_prefix" -name '__pycache__' -type d -prune -exec rm -rf {} +
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -m644 THIRD_PARTY_LICENSES "$pkgdir$_prefix/THIRD_PARTY_LICENSES"

  # systemd --user reads units from here too, so enabling it is the only step left to the operator
  install -Dm644 "$srcdir/basalt-inference.service" \
    "$pkgdir/usr/lib/systemd/user/basalt-inference.service"
}
