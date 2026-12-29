# Maintainer: basxto <archlinux basxto de>
pkgname=trellis-cpp-vulkan
pkgver=0.8.1
pkgrel=1
pkgdesc="TRELLIS.2 image-to-3D in C++/GGML with Vulkan backend"
arch=('x86_64')
url="https://github.com/pwilkin/trellis.cpp"
license=('MIT')
provides=('trellis-cpp')
conflicts=('trellis-cpp')
depends=(
  'glibc'
  'libgcc'
  'libstdc++'
  'vulkan-icd-loader'
  'vulkan-driver'
)
makedepends=(
  'cmake'
  'git'
  'vulkan-headers'
  'spirv-headers'
)

source=(
  "$pkgname::git+https://github.com/pwilkin/trellis.cpp.git#tag=v${pkgver}"
)

sha256sums=('d9ce620b5d80351eba66ca935e204859dd2e487b058f2e81c23ce1ccef4d7a20')

prepare() {
  cd "$srcdir/$pkgname"

  # Fetch GGML
  git submodule update --init --recursive
}

build() {
  cd "$srcdir/$pkgname"

  cmake -S . -B build -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DGGML_VULKAN=ON

  cmake --build build \
    --target trellis-cli trellis-server trellis-devices
}

package() {
  cd "$srcdir/$pkgname"

  install -Dm755 build/trellis-cli \
    "$pkgdir/usr/bin/trellis-cli"

  install -Dm755 build/trellis-server \
    "$pkgdir/usr/bin/trellis-server"

  install -Dm755 build/trellis-devices \
    "$pkgdir/usr/bin/trellis-devices"

  install -d "${pkgdir}/usr/lib/"

  # Install GGML shared libraries
  # It installs a version that is different from GGML package,
  # but a potential file conflict
  # TODO: find a way to remove from final package
  find build -type f -name 'libggml*.so*' \
    -exec install -Dm755 '{}' "$pkgdir/usr/lib/" \;

  install -Dm644 LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
