# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of uqtasks:
# the same files and dependencies, without compiling anything.

pkgname=uqtasks-bin
pkgver=0.2.4
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/uqtasks'
pkgdesc='uQ'\''s task manager: apps and processes grouped by app, with CPU, memory and GPU use, scdr priorities and End task (prebuilt)'
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'glibc' 'gcc-libs' 'hicolor-icon-theme' 'polkit')
optdepends=('qt6-wayland: run natively on Wayland' 'uq: Task manager page in uQ Settings' 'scdr: see and set app priorities')
provides=('uqtasks=0.2.4')
conflicts=('uqtasks' 'uq<0.3.41')
options=('!strip' '!debug')
source=('uqtasks-0.2.4-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/uqtasks/releases/download/v0.2.4/uqtasks-0.2.4-1-x86_64.pkg.tar.zst')
noextract=('uqtasks-0.2.4-1-x86_64.pkg.tar.zst')
sha256sums=('1e7c8dc785b4431c1fa5da8542850a7aa18d4b2e2dc0b2f454efea6cc207d132')

package() {
    bsdtar -xpf "$srcdir/uqtasks-0.2.4-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/uqtasks" ] || mv "$pkgdir/usr/share/licenses/uqtasks" "$pkgdir/usr/share/licenses/uqtasks-bin"
}
