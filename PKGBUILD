# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of scale_tail:
# the same files and dependencies, without compiling anything.

pkgname=scale_tail-bin
pkgver=0.7.3
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/scale_tail'
pkgdesc='System-tray control centre for the Tailscale CLI (prebuilt)'
license=('MIT')
depends=('tailscale' 'gcc-libs' 'glibc' 'dbus' 'hicolor-icon-theme')
optdepends=('libnotify: notifications (notify-send)' 'xdg-utils: open login and release pages in the browser' 'wl-clipboard: copy IPs and names (Wayland)' 'xclip: copy IPs and names (X11)' 'zenity: pick files to send with Taildrop' 'uq: Tailscale tile in uQ quick settings instead of the tray')
provides=('scale_tail=0.7.3')
conflicts=('scale_tail')
options=('!strip' '!debug')
source=('scale_tail-0.7.3-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/scale_tail/releases/download/v0.7.3/scale_tail-0.7.3-1-x86_64.pkg.tar.zst')
noextract=('scale_tail-0.7.3-1-x86_64.pkg.tar.zst')
sha256sums=('7a686749572e30967fe7c4f311bc49dfb6fb427dce8c020873eb58e590d826dc')

package() {
    bsdtar -xpf "$srcdir/scale_tail-0.7.3-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
}
