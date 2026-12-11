# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of noti-fi:
# the same files and dependencies, without compiling anything.

pkgname=noti-fi-bin
pkgver=0.28.1
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/noti-fi'
pkgdesc='Notification daemon (notifd), command line (notify) and control panel for KDE Plasma and Hyprland on Wayland (prebuilt)'
license=('MIT')
depends=('quickshell' 'qt6-base' 'qt6-declarative' 'kirigami' 'qqc2-desktop-style' 'sqlite' 'dbus' 'pipewire')
optdepends=('qt6-multimedia: audio and video players in popups' 'flatpak: per-app notification permissions for Flatpak apps' 'uq: the Notifications page in uQ Settings')
provides=('noti-fi=0.28.1')
conflicts=('noti-fi' 'uq<0.3.41')
options=('!strip' '!debug')
source=('noti-fi-0.28.1-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/noti-fi/releases/download/v0.28.1/noti-fi-0.28.1-1-x86_64.pkg.tar.zst')
noextract=('noti-fi-0.28.1-1-x86_64.pkg.tar.zst')
sha256sums=('d70524f45c6824260529cc0eaf3787f09a15ab27b620d9d78a7a10009d12e38f')

package() {
    bsdtar -xpf "$srcdir/noti-fi-0.28.1-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/noti-fi" ] || mv "$pkgdir/usr/share/licenses/noti-fi" "$pkgdir/usr/share/licenses/noti-fi-bin"
}
