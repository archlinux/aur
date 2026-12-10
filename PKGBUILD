# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of uqexec:
# the same files and dependencies, without compiling anything.

pkgname=uqexec-bin
pkgver=0.1.6
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/uqexec'
pkgdesc='uQ'\''s Windows app support: install and run .exe and .msi programs in their own sandbox, with app menu entries (prebuilt)'
license=('GPL-3.0-or-later' 'LGPL-2.1-or-later')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'glibc' 'gcc-libs' 'hicolor-icon-theme' 'wine' 'wine-mono' 'wine-gecko' 'bubblewrap' 'xdg-dbus-proxy' 'icoutils' 'glib2' 'kwindowsystem' 'libx11' 'libxcb' 'libxtst' 'xcb-util' 'xcb-util-image' 'xcb-util-wm')
optdepends=('umu-launcher: run apps and games on Proton (multilib)' 'qt6-wayland: run the window natively on Wayland' 'uq: Windows apps page in uQ Settings')
provides=('uqexec=0.1.6')
conflicts=('uqexec' 'uq<0.3.41')
options=('!strip' '!debug')
source=('uqexec-0.1.6-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/uqexec/releases/download/v0.1.6/uqexec-0.1.6-1-x86_64.pkg.tar.zst')
noextract=('uqexec-0.1.6-1-x86_64.pkg.tar.zst')
sha256sums=('8a88da60f6019effeb316d6ea126e63c888d6ee13788bfa976b37f6f212b5f27')

package() {
    bsdtar -xpf "$srcdir/uqexec-0.1.6-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/uqexec" ] || mv "$pkgdir/usr/share/licenses/uqexec" "$pkgdir/usr/share/licenses/uqexec-bin"
}
