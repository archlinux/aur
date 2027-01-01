# Maintainer: Sergey Kovalyov
# Contributor: Christian Hammacher <chr.hammacher@gmail.com>
# Contributor: saber-nyan <saber-nyan@ya.ru>
# Based on aur/basalt-inference. Keep its CLI and systemd unit names.

pkgname=basalt-ampere-inference
pkgver=0.12.0.ampere.4
pkgrel=1
# v0.12.0-ampere.4
_commit=223fe496f08d28cb158a58f96ab6112185616886
pkgdesc='Local LLM inference engine for NVIDIA Ampere (sm_86 or sm_80)'
arch=(x86_64)
url='https://github.com/dunkman/Basalt-Ampere'
license=(MIT)
depends=(cuda python)
optdepends=('ffmpeg: video input')
makedepends=(git cmake ninja uv)
provides=("basalt-inference=${pkgver%.ampere.*}")
conflicts=(basalt-inference basalt-inference-git)
install=basalt-inference.install
source=("Basalt-Ampere::git+$url.git#commit=$_commit"
        basalt-inference.service)
sha256sums=('SKIP'
            'c786a9609be24695b4a33dac172b4249f87cd80fca403ddd1160e29a95b5ff19')

_prefix=/usr/lib/basalt

build() {
	cd Basalt-Ampere
	# RTX 30 series by default. For A100/A30 use BASALT_CUDA_ARCH=80.
	local arch_cc="${BASALT_CUDA_ARCH:-86}"
	case "$arch_cc" in
		80|86) ;;
		*) error 'BASALT_CUDA_ARCH must be 80 or 86'; return 1 ;;
	esac
	# makepkg under sudo (AUR helpers) loses CUDA_PATH and /opt/cuda/bin, and CMake only searches /usr/local/cuda
	local cuda_root="${CUDAToolkit_ROOT:-${CUDA_PATH:-/opt/cuda}}"
	export CUDAToolkit_ROOT="$cuda_root"
	export PATH="$cuda_root/bin:$PATH"
	# CXXFLAGS passed explicitly because a reused build/ keeps its cached CMAKE_CXX_FLAGS
	cmake -S . -B build -G Ninja \
		-DCMAKE_BUILD_TYPE=Release \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCMAKE_CXX_FLAGS="$CXXFLAGS" \
		-DCMAKE_CUDA_COMPILER="$cuda_root/bin/nvcc" \
		-DBASALT_MODELS="${BASALT_MODELS:-all}" \
		-DCMAKE_CUDA_ARCHITECTURES="$arch_cc" \
		-DCMAKE_SKIP_RPATH=ON \
		-DBUILD_TESTING=OFF \
		-DWERROR=OFF
	# peak nvcc memory scales with the job count: BASALT_JOBS=4 makepkg -si
	cmake --build build -- -j "${BASALT_JOBS:-$(nproc)}"
}

package() {
	cd Basalt-Ampere
	# upstream has no install() rules, the binaries land in the source tree's bin/
	install -d "$pkgdir/usr/bin"
	local b d
	for b in basalt basalt-bench basalt-device basalt-vision; do
		install -Dm755 "bin/$b" "$pkgdir$_prefix/bin/$b"
		ln -sfn "$_prefix/bin/$b" "$pkgdir/usr/bin/basalt-inference${b#basalt}"
	done

	for d in serve tools data; do
		cp -a "$d" "$pkgdir$_prefix/"
	done
	find "$pkgdir$_prefix" -name __pycache__ -type d -prune -exec rm -rf {} +

	# `basalt serve` runs the .venv beside the tree, and `basalt doctor` checks it against the shipped uv.lock.
	# A Python minor bump (3.14 -> 3.15) orphans its site-packages, so rebuild after one.
	install -Dm644 pyproject.toml "$pkgdir$_prefix/pyproject.toml"
	install -m644 uv.lock "$pkgdir$_prefix/uv.lock"
	UV_PROJECT_ENVIRONMENT="$pkgdir$_prefix/.venv" \
		uv sync --locked --project "$srcdir/Basalt-Ampere" --python /usr/bin/python3 --python-preference only-system
	# the venv scripts bake the build-time path into their shebangs and VIRTUAL_ENV lines
	find "$pkgdir$_prefix/.venv/bin" -type f -exec sed -i "s|$pkgdir/|/|g" {} +

	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -m644 THIRD_PARTY_LICENSES "$pkgdir$_prefix/THIRD_PARTY_LICENSES"
	install -Dm644 "$srcdir/basalt-inference.service" "$pkgdir/usr/lib/systemd/user/basalt-inference.service"
}
