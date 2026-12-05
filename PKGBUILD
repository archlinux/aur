# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of appofholding:
# the same files and dependencies, without compiling anything.

pkgname=appofholding-bin
pkgver=0.12.11
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/appofholding'
pkgdesc='AppImage manager: menu integration, updates, launch options and sandboxing (prebuilt)'
license=('GPL-3.0-or-later')
depends=('libgcc' 'libstdc++' 'glibc' 'bubblewrap' 'xdg-dbus-proxy' 'qt6-base' 'qt6-declarative' 'qt6-svg' 'kirigami' 'qqc2-desktop-style' 'hicolor-icon-theme')
optdepends=('zsync: delta updates for AppImages that publish .zsync files' 'libnotify: desktop notifications from the background updater' 'uq: AppImages page, update tile and app-menu actions in the uQ desktop')
provides=('appofholding=0.12.11')
conflicts=('appofholding' 'oysterav<0.5.0' 'uq<0.3.41')
options=('!strip' '!debug')
source=('appofholding-0.12.11-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/appofholding/releases/download/v0.12.11/appofholding-0.12.11-1-x86_64.pkg.tar.zst')
noextract=('appofholding-0.12.11-1-x86_64.pkg.tar.zst')
sha256sums=('0de4b7ec911aa0ea4d21d403ab54b39ee26afe0b7496b7be5b082a95f8bfb29b')

package() {
    bsdtar -xpf "$srcdir/appofholding-0.12.11-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/appofholding" ] || mv "$pkgdir/usr/share/licenses/appofholding" "$pkgdir/usr/share/licenses/appofholding-bin"
}
