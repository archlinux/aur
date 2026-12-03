# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of uqview:
# the same files and dependencies, without compiling anything.

pkgname=uqview-bin
pkgver=0.2.0
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/uqview'
pkgdesc='Fast image and PDF viewer for uQ: view, mark up and set as wallpaper (prebuilt)'
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'qt6-imageformats' 'kimageformats' 'poppler-qt6' 'xdg-utils' 'gcc-libs' 'glibc')
optdepends=('uq: Set as wallpaper, the uQ theme and the uQview page in uQ Settings' 'qt6-wayland: native Wayland window' 'glib2: move pictures on other drives to their trash (gio)')
provides=('uqview=0.2.0')
conflicts=('uqview' 'uq<0.3.41')
options=('!strip' '!debug')
source=('uqview-0.2.0-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/uqview/releases/download/v0.2.0/uqview-0.2.0-1-x86_64.pkg.tar.zst')
noextract=('uqview-0.2.0-1-x86_64.pkg.tar.zst')
sha256sums=('8975babfc6f508ebfab56a72a2a1c4e79580601fad03eb16414129225712392c')

package() {
    bsdtar -xpf "$srcdir/uqview-0.2.0-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
}
