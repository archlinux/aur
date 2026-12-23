# Maintainer: Christian Hammacher <chr.hammacher@gmail.com>
# Contributor: saber-nyan <saber-nyan@ya.ru>
# Release counterpart of basalt-inference-git, whose layout, unit and install hook it keeps.
# Named basalt-inference, not basalt: aur/basalt and aur/basalt-bin are unrelated software and own /usr/bin/basalt.

# Models to build: "all" (upstream's own list) or a semicolon list, e.g. BASALT_MODELS='qwen4exp' makepkg -si
# A model left out is not compiled, and the engine refuses its packs.
_basalt_models=all

# bin/ beside serve/, tools/ and data/: everything finds the tree by walking up from its own path
_prefix=/usr/lib/basalt

pkgname=basalt-inference
pkgver=0.11.0
pkgrel=2
pkgdesc='Local inference engine optimized for NVIDIA Blackwell (sm_120)'
arch=(x86_64)
url='https://github.com/jesdga95/basalt'
license=(MIT)
depends=(cuda python)
optdepends=('ffmpeg: video input')
makedepends=(cmake ninja uv)
conflicts=(basalt-inference-git)
install=basalt-inference.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        basalt-inference.service)
sha256sums=('d618c4821fd89fb5324ffee363ac3adc57fb8d33d058828ec31cdcbcfe5e62bd'
            'fe5fd2d9ce5edc62f0fd85db012b515f37086b4d2fc68a29bc89d6f7c6f708ff')

build() {
	cd "basalt-$pkgver"
	# upstream stamps the binaries with `git rev-parse HEAD`, which would find the packaging repo around $srcdir
	export GIT_CEILING_DIRECTORIES="$srcdir"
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
		-DBASALT_MODELS="${BASALT_MODELS:-$_basalt_models}" \
		-DCMAKE_CUDA_ARCHITECTURES=120 \
		-DCMAKE_SKIP_RPATH=ON \
		-DBUILD_TESTING=OFF \
		-DWERROR=OFF
	# peak nvcc memory scales with the job count: BASALT_JOBS=4 makepkg -si
	cmake --build build -- -j "${BASALT_JOBS:-$(nproc)}"
}

package() {
	cd "basalt-$pkgver"
	# upstream has no install() rules, the binaries land in the source tree's bin/
	install -d "$pkgdir/usr/bin"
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
		uv sync --locked --project "$srcdir/basalt-$pkgver" --python /usr/bin/python3 --python-preference only-system
	# the venv scripts bake the build-time path into their shebangs and VIRTUAL_ENV lines
	find "$pkgdir$_prefix/.venv/bin" -type f -exec sed -i "s|$pkgdir/|$_prefix/|g" {} +

	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -m644 THIRD_PARTY_LICENSES "$pkgdir$_prefix/THIRD_PARTY_LICENSES"
	install -Dm644 "$srcdir/basalt-inference.service" "$pkgdir/usr/lib/systemd/user/basalt-inference.service"
}
