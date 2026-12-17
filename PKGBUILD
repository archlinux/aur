# Maintainer: TheAssFoundation <356856693+TheAssFoundation@users.noreply.github.com>
# Based on Firstp1ck's MIT-licensed aur-pkgbuilder.
pkgname=assaurus
pkgver=0.2.0
pkgrel=1
pkgdesc='GTK4 AUR maintainer workbench with SSH setup and OpenPGP signing'
arch=('x86_64')
url='https://github.com/TheAssFoundation/assaurus'
license=('MIT')
depends=('gtk4' 'libadwaita' 'hicolor-icon-theme' 'glibc' 'gcc-libs' 'git'
         'openssh' 'gnupg' 'pacman' 'pacman-contrib' 'xdg-utils')
makedepends=('cargo' 'cmake')
optdepends=('base-devel: build packages with makepkg'
            'namcap: check recipes and built packages'
            'shellcheck: check shell syntax')
options=('!lto' '!debug')
_commit=d3fe4326901567f2fc29835e2fd3aeceb3be6e3c
source=("$pkgname-$pkgver.tar.gz::https://codeload.github.com/TheAssFoundation/assaurus/tar.gz/$_commit")
sha256sums=('73e30a74e2ae1f813b297748afdcd3c03291562db23155cd20cbd638b709ad21')

prepare() {
    cd "$pkgname-$_commit"
    cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
    cd "$pkgname-$_commit"
    cargo build --frozen --release
}

check() {
    cd "$pkgname-$_commit"
    cargo test --frozen --bin assaurus
}

package() {
    cd "$pkgname-$_commit"
    install -Dm755 "${CARGO_TARGET_DIR:-target}/release/assaurus" "$pkgdir/usr/bin/assaurus"
    install -Dm644 data/assaurus.desktop "$pkgdir/usr/share/applications/assaurus.desktop"
    install -Dm644 data/assets/pkg-builder.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/assaurus.svg"
    install -Dm644 config/i18n.yml "$pkgdir/usr/share/assaurus/config/i18n.yml"
    install -Dm644 -t "$pkgdir/usr/share/assaurus/locales" config/locales/*.yml
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/assaurus/LICENSE"
    install -Dm644 .github/README.rst "$pkgdir/usr/share/doc/assaurus/README.rst"
}
