# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of uqview:
# the same files and dependencies, without compiling anything.

pkgname=uqview-bin
pkgver=0.3.3
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/uqview'
pkgdesc='Fast image and PDF viewer for uQ: view, mark up and set as wallpaper (prebuilt)'
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'qt6-imageformats' 'kimageformats' 'poppler-qt6' 'xdg-utils' 'gcc-libs' 'glibc')
optdepends=('uq: Set as wallpaper, the uQ theme and the uQview page in uQ Settings' 'qt6-wayland: native Wayland window' 'glib2: move pictures on other drives to their trash (gio)')
provides=('uqview=0.3.2')
conflicts=('uqview' 'uq<0.3.41')
options=('!strip' '!debug')
source=('uqview-0.3.3-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/uqview/releases/download/v0.3.3/uqview-0.3.3-1-x86_64.pkg.tar.zst')
noextract=('uqview-0.3.2-1-x86_64.pkg.tar.zst')
sha256sums=('652875db5d9cb4d2e81a7ba03f6de73c082ddfdc20f79684b1d9cb9b1a0ab29a')

package() {
    bsdtar -xpf "$srcdir/uqview-0.3.2-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/uqview" ] || mv "$pkgdir/usr/share/licenses/uqview" "$pkgdir/usr/share/licenses/uqview-bin"
}
