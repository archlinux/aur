# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of appofholding:
# the same files and dependencies, without compiling anything.

pkgname=appofholding-bin
pkgver=0.12.7
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/appofholding'
pkgdesc='AppImage manager: menu integration, updates, launch options and sandboxing (prebuilt)'
license=('GPL-3.0-or-later')
depends=('libgcc' 'libstdc++' 'glibc' 'bubblewrap' 'xdg-dbus-proxy' 'qt6-base' 'qt6-declarative' 'qt6-svg' 'kirigami' 'qqc2-desktop-style' 'hicolor-icon-theme')
optdepends=('zsync: delta updates for AppImages that publish .zsync files' 'libnotify: desktop notifications from the background updater' 'uq: AppImages page, update tile and app-menu actions in the uQ desktop')
provides=('appofholding=0.12.7')
conflicts=('appofholding' 'oysterav<0.5.0' 'uq<0.3.41')
options=('!strip' '!debug')
source=('appofholding-0.12.7-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/appofholding/releases/download/v0.12.7/appofholding-0.12.7-1-x86_64.pkg.tar.zst')
noextract=('appofholding-0.12.7-1-x86_64.pkg.tar.zst')
sha256sums=('b9ef4ccfa53e5b9442a66c30e533671f9c62de2d0ced9ee9b934ecc88430be0f')

package() {
    bsdtar -xpf "$srcdir/appofholding-0.12.7-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
}
