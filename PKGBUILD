# Maintainer: R3dWolfie (https://github.com/R3dWolfie)
# Builds R3DBrowser from a release tag.
# pacman keeps a copy installed this way up to date; it never replaces itself.
pkgname=r3dbrowser
pkgver=0.4.0
pkgrel=1
pkgdesc="A fast, light web browser built on WebKitGTK"
arch=('x86_64' 'aarch64')
url="https://github.com/R3dWolfie/R3DBrowser"
# Apache-2.0 is for the bundled Readability (reader view). Both are common licences on Arch.
license=('MPL-2.0' 'Apache-2.0')
depends=('webkitgtk-6.0>=2.52' 'libadwaita>=1:1.6' 'gtk4>=1:4.18' 'libsecret' 'libsoup3' 'sqlite'
         'glib2' 'pango' 'cairo' 'graphene' 'libgcc' 'glibc')
optdepends=('nss: import passwords from Firefox' 'gst-plugins-bad: video calls in web pages')
makedepends=('cargo' 'git')
source=("$pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

prepare() {
    cd "$pkgname"
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    cd "$pkgname"
    cargo build --frozen --release --bin R3DBrowser
}

check() {
    cd "$pkgname"
    cargo test --frozen
}

package() {
    cd "$pkgname"
    install -Dm755 target/release/R3DBrowser "$pkgdir/usr/bin/R3DBrowser"
    install -Dm644 data/com.r3dwolfie.r3dbrowser.desktop -t "$pkgdir/usr/share/applications/"
    install -Dm644 data/logo.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/com.r3dwolfie.r3dbrowser.png"
}
