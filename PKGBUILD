# Maintainer: qxb3 <qxbthree@gmail.com>

pkgname=welp
pkgver=1.4.0
pkgrel=2
pkgdesc="A very cool Wayland wallpaper daemon with shader transitions"
arch=('x86_64' 'aarch64')
url="https://github.com/qxb3/welp"
license=('MIT')
depends=('wayland' 'libffi' 'shaderc' 'ffmpeg')
makedepends=('cargo' 'cmake' 'gcc' 'python' 'pkgconf')
# zstd-sys compiles its bundled C sources with $CFLAGS; makepkg's default
# -flto=auto produces objects rust-lld then cannot link (undefined ZSTD_*).
options=(!lto)
optdepends=(
  'mesa: GL backend'
  'vulkan-icd-loader: Vulkan backend'
)
conflicts=('welp-bin')
source=("$pkgname-$pkgver.tar.gz::https://github.com/qxb3/welp/archive/v$pkgver.tar.gz")
sha256sums=('0f2e80239ae8f33f1d79c97f531cc06301088e7c01a56e7cb1e40895f7b7491e')

build() {
  cd "$pkgname-$pkgver"
  # The Vulkan backend links the distro's shaderc (depends above) instead of compiling a
  # bundled copy, which is what the packaging guidance asks for.
  cargo build --release --locked --features vulkan
}

check() {
  cd "$pkgname-$pkgver"
  # Both work without a compositor, so they are safe inside a build sandbox.
  ./target/release/welp --version | grep -qx "welp $pkgver"
  ./target/release/welp list-transitions | grep -qx fade
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/welp "$pkgdir/usr/bin/welp"
  install -Dm644 contrib/welp.1 "$pkgdir/usr/share/man/man1/welp.1"
  install -Dm644 contrib/welp.service "$pkgdir/usr/lib/systemd/user/welp.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  # The upstream unit points at the /usr/local prefix used by `install` in the README.
  sed -i 's|/usr/local/bin/welp|/usr/bin/welp|' "$pkgdir/usr/lib/systemd/user/welp.service"
}
