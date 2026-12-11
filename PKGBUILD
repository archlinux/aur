# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of kyko:
# the same files and dependencies, without compiling anything.

pkgname=kyko-bin
pkgver=1.9.1
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/kyko'
pkgdesc='Drop-down terminal for uQ and other Wayland desktops (prebuilt)'
license=('MIT')
depends=('gcc-libs' 'qt6-base' 'qt6-declarative' 'qt6-wayland' 'layer-shell-qt' 'hicolor-icon-theme')
optdepends=('xdg-utils: open links' 'less: Ctrl+Shift+H shows the scrollback in a pager' 'libcanberra: terminal.bell = "sound"' 'unicode-character-database: Ctrl+Shift+U finds characters by name' 'fish: suggestions complete subcommands and flags in any shell')
provides=('kyko=1.9.1')
conflicts=('kyko' 'uq<0.3.41')
options=('!strip' '!debug')
source=('kyko-1.9.1-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/kyko/releases/download/v1.9.1/kyko-1.9.1-1-x86_64.pkg.tar.zst')
noextract=('kyko-1.9.1-1-x86_64.pkg.tar.zst')
sha256sums=('65406eb176292fa6d1b0af5795611e1029e59d00d5bf725b183fe6db93e63123')

package() {
    bsdtar -xpf "$srcdir/kyko-1.9.1-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/kyko" ] || mv "$pkgdir/usr/share/licenses/kyko" "$pkgdir/usr/share/licenses/kyko-bin"
}
