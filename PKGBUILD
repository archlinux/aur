# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of uqexec:
# the same files and dependencies, without compiling anything.

pkgname=uqexec-bin
pkgver=0.1.22
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/uqexec'
pkgdesc='uQ'\''s Windows app support: install and run .exe and .msi programs in their own sandbox, with app menu entries (prebuilt)'
license=('GPL-3.0-or-later' 'LGPL-2.1-or-later')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'glibc' 'gcc-libs' 'hicolor-icon-theme' 'wine' 'wine-mono' 'wine-gecko' 'bubblewrap' 'xdg-dbus-proxy' 'icoutils' 'glib2' 'kwindowsystem' 'libx11' 'libxcb' 'libxtst' 'xcb-util' 'xcb-util-image' 'xcb-util-wm' 'openssl' 'p11-kit' 'polkit' 'oysterav')
optdepends=('umu-launcher: run apps and games on Proton (multilib)' 'gamescope: upscaling (FSR 1, NIS), a choice on each app' 'mangohud: frame rate display, a choice on each app' 'qt6-wayland: run the window natively on Wayland' 'uq: Windows apps page in uQ Settings')
provides=("uqexec=$pkgver")
conflicts=('uqexec' 'uq<0.3.41')
options=('!strip' '!debug')
source=('uqexec-0.1.22-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/uqexec/releases/download/v0.1.22/uqexec-0.1.22-1-x86_64.pkg.tar.zst')
noextract=("${source[@]%%::*}")
sha256sums=('212619afbddc2a43bcbc0933fa2ce63b9b8ac4df500737294195eb64d4314362')

package() {
    bsdtar -xpf "$srcdir/${source[0]%%::*}" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/uqexec" ] || mv "$pkgdir/usr/share/licenses/uqexec" "$pkgdir/usr/share/licenses/uqexec-bin"
}
