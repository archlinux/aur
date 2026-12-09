# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=caffeine-applet-git
pkgver=0.1.5.r0.g9b94aae
pkgrel=1
pkgdesc="COSMIC applet that prevents your system from going idle"
arch=('x86_64' 'aarch64')
url="https://github.com/codevardhan/caffeine-applet"
license=('MIT')
depends=('cosmic-applets')
makedepends=(
  'cargo'
  'git'
  'just'
)
checkdepends=(
  'appstream'
  'desktop-file-utils'
)
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=('git+https://github.com/codevardhan/caffeine-applet.git'
        'justfile.patch')
sha256sums=('SKIP'
            '09bebf4c4641d43efd1dcdbe5308746456cf02ecfaa937870da9d6c43d3fd601')

pkgver() {
  cd "${pkgname%-git}"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "${pkgname%-git}"

  # Don't run gtk-update-icon-cache
  patch -Np1 -i ../justfile.patch

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "${pkgname%-git}"
  export RUSTUP_TOOLCHAIN=stable
  just build-release --frozen
}

check() {
  cd "${pkgname%-git}"
  appstreamcli validate --no-net resources/app.metainfo.xml
  desktop-file-validate resources/app.desktop
}

package() {
  cd "${pkgname%-git}"
  just rootdir="$pkgdir" install

  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
