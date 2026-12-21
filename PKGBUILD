# Maintainer: Macitron <macitron3000@gmail.com>

pkgname='polyversal-patcher'
pkgver=2.3.3
pkgrel=1
pkgdesc="A utility script for installing Committee of Zero patches for Science Adventure titles"
arch=('any')
url="https://github.com/CommitteeOfZero/polyversal-coz-linux-patcher"
license=('MIT')
depends=('bash' 'curl' 'protontricks' 'zenity' 'xdg-utils')
optdepends=('flatpak: fall back on Flatpak Protontricks in case of system Protontricks failure')
source=("git+$url.git#tag=$pkgver")
_srcdir="polyversal-coz-linux-patcher"
b2sums=('bd5edc8b0574a6e301d8b463a727f4588b938441cc5aae86ce6ce597bdd8fdcd4e6aa8b8fc82e7463ef54d0c12482ba04f21984c43104d1bd631a12afd7abed0')

prepare() {
    cd "$_srcdir"

    # Store data in ~/.local/share rather than the script's local directory,
    # as you might if you just download the tarball
    sed -i 's|^DATADIR=.*|DATADIR=${XDG_DATA_HOME:-$HOME/.local/share}/polyversal-patcher|' ./polyversal

    # Stamp in the version for --version. The 'aur' channel skips the update check
    sed -i -e "s/^readonly VERSION=.*/readonly VERSION=$pkgver/"    \
           -e "s/^readonly CHANNEL=.*/readonly CHANNEL=aur/"        \
           ./polyversal
}

package() {
    cd "$_srcdir"

    # Binary, license
    install -Dm755 ./polyversal "$pkgdir/usr/bin/polyversal"
    install -Dm644 ./LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Documentation
    local _docdir="$pkgdir/usr/share/doc/$pkgname"
    install -Dm644 ./README.md "$_docdir/README.md"
    install -Dm644 -t "$_docdir/docs" ./docs/*.md
}
