# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of uqword:
# the same files and dependencies, without compiling anything.

pkgname=uqword-bin
pkgver=0.2.1
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/uqword'
pkgdesc='uQ'\''s text editor: notes, plain text and code in a Qt Quick window that follows the uQ theme (prebuilt)'
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'syntax-highlighting' 'glibc' 'gcc-libs' 'hicolor-icon-theme')
optdepends=('qt6-wayland: run natively on Wayland' 'uq: Text editor page in uQ Settings, notes and recent files in the launcher' 'polkit: edit system files as administrator')
provides=('uqword=0.2.1')
conflicts=('uqword' 'uq<0.3.41')
options=('!strip' '!debug')
source=('uqword-0.2.1-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/uqword/releases/download/v0.2.1/uqword-0.2.1-1-x86_64.pkg.tar.zst')
noextract=('uqword-0.2.1-1-x86_64.pkg.tar.zst')
sha256sums=('d7d6a7c6a2df669f4c91e7269b7b0783d7a6742618a2eaf2c77e3e278ee34118')

package() {
    bsdtar -xpf "$srcdir/uqword-0.2.1-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/uqword" ] || mv "$pkgdir/usr/share/licenses/uqword" "$pkgdir/usr/share/licenses/uqword-bin"
}
