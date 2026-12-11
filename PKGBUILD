# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of reelo:
# the same files and dependencies, without compiling anything.

pkgname=reelo-bin
pkgver=0.2.2
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/reelo'
pkgdesc='uQ'\''s media player: mpv'\''s engine in a Qt Quick window that follows the uQ theme, with MPRIS (prebuilt)'
license=('GPL-3.0-or-later')
depends=('mpv' 'qt6-base' 'qt6-declarative' 'qt6-svg' 'glibc' 'gcc-libs' 'hicolor-icon-theme')
optdepends=('yt-dlp: play video pages (YouTube and the like) from an address' 'qt6-wayland: run natively on Wayland' 'uq: Media player page in uQ Settings')
provides=('reelo=0.2.2')
conflicts=('reelo' 'uq<0.3.41')
options=('!strip' '!debug')
source=('reelo-0.2.2-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/reelo/releases/download/v0.2.2/reelo-0.2.2-1-x86_64.pkg.tar.zst')
noextract=('reelo-0.2.2-1-x86_64.pkg.tar.zst')
sha256sums=('66ac2505406072b6ebc01351354b5031d0b040839294f37f864d6d6e7c5be6b0')

package() {
    bsdtar -xpf "$srcdir/reelo-0.2.2-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/reelo" ] || mv "$pkgdir/usr/share/licenses/reelo" "$pkgdir/usr/share/licenses/reelo-bin"
}
