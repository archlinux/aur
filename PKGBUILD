# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of bindaru:
# the same files and dependencies, without compiling anything.

pkgname=bindaru-bin
pkgver=0.1.17
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/bindaru'
pkgdesc='pacman and AUR package store for uQ, with a visible AUR review gate (prebuilt)'
license=('GPL-3.0-or-later')
depends=('pacman' 'polkit' 'git' 'base-devel' 'curl' 'qt6-declarative' 'kirigami')
optdepends=('uq: the Software page in uQ Settings')
provides=('bindaru=0.1.17')
conflicts=('bindaru' 'bindle<0.1.47' 'oysterav<0.5.0' 'uq<0.3.41')
options=('!strip' '!debug')
source=('bindaru-0.1.17-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/bindaru/releases/download/v0.1.17/bindaru-0.1.17-1-x86_64.pkg.tar.zst')
noextract=('bindaru-0.1.17-1-x86_64.pkg.tar.zst')
sha256sums=('7c78b28d33e8984819eb5cb7b4857f91aa8c8e71564faba117b3d39305aae790')

package() {
    bsdtar -xpf "$srcdir/bindaru-0.1.17-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/bindaru" ] || mv "$pkgdir/usr/share/licenses/bindaru" "$pkgdir/usr/share/licenses/bindaru-bin"
}
