# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of noti-fi:
# the same files and dependencies, without compiling anything.

pkgname=noti-fi-bin
pkgver=0.26.3
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/noti-fi'
pkgdesc='Notification daemon (notifd), command line (notify) and control panel for KDE Plasma and Hyprland on Wayland (prebuilt)'
license=('MIT')
depends=('quickshell' 'qt6-base' 'qt6-declarative' 'kirigami' 'qqc2-desktop-style' 'sqlite' 'dbus' 'pipewire')
optdepends=('qt6-multimedia: audio and video players in popups' 'flatpak: per-app notification permissions for Flatpak apps' 'uq: the Notifications page in uQ Settings')
provides=('noti-fi=0.26.3')
conflicts=('noti-fi' 'uq<0.3.41')
options=('!strip' '!debug')
source=('noti-fi-0.26.3-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/noti-fi/releases/download/v0.26.3/noti-fi-0.26.3-1-x86_64.pkg.tar.zst')
noextract=('noti-fi-0.26.3-1-x86_64.pkg.tar.zst')
sha256sums=('7a8fa338923d63a1e0fbc82930bc4cd0db823b3e70c1086a0750a5aac18fae6c')

package() {
    bsdtar -xpf "$srcdir/noti-fi-0.26.3-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/noti-fi" ] || mv "$pkgdir/usr/share/licenses/noti-fi" "$pkgdir/usr/share/licenses/noti-fi-bin"
}
