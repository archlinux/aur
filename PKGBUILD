# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of scale_tail:
# the same files and dependencies, without compiling anything.

pkgname=scale_tail-bin
pkgver=0.8.2
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/scale_tail'
pkgdesc='System-tray control centre for the Tailscale CLI (prebuilt)'
license=('MIT')
depends=('tailscale' 'gcc-libs' 'glibc' 'dbus' 'hicolor-icon-theme' 'iproute2')
optdepends=('libnotify: notifications (notify-send)' 'xdg-utils: open login and release pages in the browser' 'wl-clipboard: copy IPs and names (Wayland)' 'xclip: copy IPs and names (X11)' 'zenity: pick files to send with Taildrop' 'polkit: ask once for the admin password that lets you control Tailscale' 'nftables: open kill switches for Tailscale while another VPN is on' 'uq: Tailscale tile in uQ quick settings instead of the tray')
provides=('scale_tail=0.8.2')
conflicts=('scale_tail' 'uq<0.3.41')
install='scale_tail-bin.install'
options=('!strip' '!debug')
source=('scale_tail-0.8.2-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/scale_tail/releases/download/v0.8.2/scale_tail-0.8.2-1-x86_64.pkg.tar.zst')
noextract=('scale_tail-0.8.2-1-x86_64.pkg.tar.zst')
sha256sums=('1d457477b18ade191156193c745dac5d60143dc88b47af700bd80f3a0b68a377')

package() {
    bsdtar -xpf "$srcdir/scale_tail-0.8.2-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/scale_tail" ] || mv "$pkgdir/usr/share/licenses/scale_tail" "$pkgdir/usr/share/licenses/scale_tail-bin"
}
