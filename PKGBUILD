# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of kyko:
# the same files and dependencies, without compiling anything.

pkgname=kyko-bin
pkgver=1.4.3
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/kyko'
pkgdesc='Drop-down terminal for uQ and other Wayland desktops (prebuilt)'
license=('MIT')
depends=('gcc-libs' 'qt6-base' 'qt6-declarative' 'qt6-wayland' 'layer-shell-qt' 'hicolor-icon-theme')
optdepends=('xdg-utils: open links' 'less: Ctrl+Shift+H shows the scrollback in a pager' 'libcanberra: terminal.bell = "sound"' 'unicode-character-database: Ctrl+Shift+U finds characters by name')
provides=('kyko=1.4.3')
conflicts=('kyko' 'uq<0.3.41')
options=('!strip' '!debug')
source=('kyko-1.4.3-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/kyko/releases/download/v1.4.3/kyko-1.4.3-1-x86_64.pkg.tar.zst')
noextract=('kyko-1.4.3-1-x86_64.pkg.tar.zst')
sha256sums=('3cba101fa5ad4b9dd3d5cabd718ff469690f09ebbb2da2ed596c908209651e8f')

package() {
    bsdtar -xpf "$srcdir/kyko-1.4.3-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/kyko" ] || mv "$pkgdir/usr/share/licenses/kyko" "$pkgdir/usr/share/licenses/kyko-bin"
}
