# Maintainer: Matvel007 <Matvel007@users.noreply.github.com>
pkgname=mechrevocenterdistro
pkgver=1.0.2
pkgrel=1
pkgdesc='Linux control center for MECHREVO laptops'
arch=('x86_64')
url='https://github.com/Matvel007/MechrevoCenterDistro'
license=('MIT' 'GPL-2.0-only')
depends=('glibc' 'gcc-libs' 'glib2' 'gtk3' 'gtk-layer-shell' 'webkit2gtk-4.1'
         'coreutils' 'polkit' 'dkms' 'systemd')
makedepends=('cargo' 'git')
optdepends=('libkscreen: refresh rate control in KDE Plasma (kscreen-doctor)'
            'linux-headers: INOU driver for the standard Arch kernel'
            'linux-lts-headers: INOU driver for the LTS kernel')
install=mechrevocenterdistro.install
source=("$pkgname::git+$url.git#tag=v$pkgver-$pkgrel")
sha256sums=('SKIP')

prepare() {
    cd "$pkgname"
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "$pkgname"
    cargo build --frozen --release --workspace --bins --target-dir target
}

package() {
    cd "$pkgname"
    sh packaging/build-package.sh --stage "$pkgdir"
}
