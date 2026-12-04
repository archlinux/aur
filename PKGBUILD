# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of noti-fi:
# the same files and dependencies, without compiling anything.

pkgname=noti-fi-bin
pkgver=0.26.2
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/noti-fi'
pkgdesc='Notification daemon (notifd), command line (notify) and control panel for KDE Plasma and Hyprland on Wayland (prebuilt)'
license=('MIT')
depends=('quickshell' 'qt6-base' 'qt6-declarative' 'kirigami' 'qqc2-desktop-style' 'sqlite' 'dbus' 'pipewire')
optdepends=('qt6-multimedia: audio and video players in popups' 'flatpak: per-app notification permissions for Flatpak apps' 'uq: the Notifications page in uQ Settings')
provides=('noti-fi=0.26.2')
conflicts=('noti-fi' 'uq<0.3.41')
options=('!strip' '!debug')
source=('noti-fi-0.26.2-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/noti-fi/releases/download/v0.26.2/noti-fi-0.26.2-1-x86_64.pkg.tar.zst')
noextract=('noti-fi-0.26.2-1-x86_64.pkg.tar.zst')
sha256sums=('c9274bbfd19c8cdfcbca5fac27d5da9855acce8aec51d85254b98c0a3c77385d')

package() {
    bsdtar -xpf "$srcdir/noti-fi-0.26.2-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
}
