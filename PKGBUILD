# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of kyko:
# the same files and dependencies, without compiling anything.

pkgname=kyko-bin
pkgver=1.10.6
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/kyko'
pkgdesc='Drop-down terminal for uQ and other Wayland desktops (prebuilt)'
license=('MIT')
depends=('gcc-libs' 'qt6-base' 'qt6-declarative' 'qt6-wayland' 'layer-shell-qt' 'hicolor-icon-theme')
optdepends=('xdg-utils: open links' 'less: Ctrl+Shift+H shows the scrollback in a pager' 'libcanberra: terminal.bell = "sound"' 'unicode-character-database: Ctrl+Shift+U finds characters by name' 'fish: suggestions complete subcommands and flags in any shell')
provides=("kyko=$pkgver")
conflicts=('kyko' 'uq<0.3.41')
options=('!strip' '!debug')
source=('kyko-1.10.6-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/kyko/releases/download/v1.10.6/kyko-1.10.6-1-x86_64.pkg.tar.zst')
noextract=("${source[@]%%::*}")
sha256sums=('31a84d8b2dd952785ab6d72cc33ed7984337ed7ef401657e1d32c3d20e15dc34')

package() {
    bsdtar -xpf "$srcdir/${source[0]%%::*}" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/kyko" ] || mv "$pkgdir/usr/share/licenses/kyko" "$pkgdir/usr/share/licenses/kyko-bin"
}
