# Maintainer: Tim Culverhouse <tim@timculverhouse.com>
pkgname=monstar-bin
pkgver=1.5.0
pkgrel=1
pkgdesc="wayland terminal based on libghostty"
arch=('x86_64' 'aarch64')
url="https://github.com/rockorager/monstar"
license=('MIT')
provides=('monstar')
conflicts=('monstar')
depends=(
  'dbus'
  'fontconfig'
  'freetype2'
  'glibc'
  'harfbuzz'
  'libxkbcommon'
  'wayland'
)
optdepends=(
  'noto-fonts-emoji: emoji support'
  'noto-fonts-cjk: CJK font support'
  'systemd: launch additional terminal windows as user services'
  'vulkan-icd-loader: GPU rendering with renderer = vulkan'
  'xdg-desktop-portal: open links and files through a desktop portal'
  'xdg-utils: open links when a desktop portal is unavailable'
)
_release="https://github.com/rockorager/monstar/releases/download/v1.5.0"
source_x86_64=("monstar-1.5.0-x86_64-linux.tar.gz::${_release}/monstar-1.5.0-x86_64-linux.tar.gz")
source_aarch64=("monstar-1.5.0-aarch64-linux.tar.gz::${_release}/monstar-1.5.0-aarch64-linux.tar.gz")
sha256sums_x86_64=('6347fc4f00e1d3e9d9b36d24812faad1972b78949d4e580754c61408f7a16c0a')
sha256sums_aarch64=('ec4802666c782f3bad46a91fd7e7c00dd57a20a219b7c3ef9bf094608e2c6797')

build() {
  :
}

check() {
  test -f "$srcdir/monstar-${pkgver}-${CARCH}-linux/share/terminfo/m/monstar"
}

package() {
  cd "$srcdir/monstar-${pkgver}-${CARCH}-linux"
  mkdir -p "$pkgdir/usr"
  cp -r bin share "$pkgdir/usr/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
