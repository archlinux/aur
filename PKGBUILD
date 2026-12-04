# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of uqportal:
# the same files and dependencies, without compiling anything.

pkgname=uqportal-bin
pkgver=0.3.1
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/uqportal'
pkgdesc='uQ'\''s file picker and Open with dialog: an xdg-desktop-portal backend in the uQ theme (prebuilt)'
license=('GPL-3.0-or-later')
depends=('xdg-desktop-portal' 'qt6-base>=6.9' 'qt6-declarative>=6.9' 'qt6-svg' 'glibc' 'gcc-libs' 'hicolor-icon-theme')
optdepends=('qt6-wayland: run natively on Wayland' 'papirus-icon-theme: the icons uQ uses' 'ffmpegthumbnailer: thumbnails of videos' 'udisks2: mount, unlock and eject drives from the side list' 'uq: File picker page in uQ Settings')
provides=('uqportal=0.3.1')
conflicts=('uqportal' 'uq<0.3.41')
install='uqportal-bin.install'
options=('!strip' '!debug')
source=('uqportal-0.3.1-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/uqportal/releases/download/v0.3.1/uqportal-0.3.1-1-x86_64.pkg.tar.zst')
noextract=('uqportal-0.3.1-1-x86_64.pkg.tar.zst')
sha256sums=('2fb142a0d01b845867fc17ccc692a690989d156072426c802b356bb9fa3343fd')

package() {
    bsdtar -xpf "$srcdir/uqportal-0.3.1-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/uqportal" ] || mv "$pkgdir/usr/share/licenses/uqportal" "$pkgdir/usr/share/licenses/uqportal-bin"
}
