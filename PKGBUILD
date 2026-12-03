# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of reelo:
# the same files and dependencies, without compiling anything.

pkgname=reelo-bin
pkgver=0.1.5
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/reelo'
pkgdesc='uQ'\''s media player: mpv'\''s engine in a Qt Quick window that follows the uQ theme, with MPRIS (prebuilt)'
license=('GPL-3.0-or-later')
depends=('mpv' 'qt6-base' 'qt6-declarative' 'qt6-svg' 'glibc' 'gcc-libs' 'hicolor-icon-theme')
optdepends=('yt-dlp: play video pages (YouTube and the like) from an address' 'qt6-wayland: run natively on Wayland' 'uq: Media player page in uQ Settings')
provides=('reelo=0.1.5')
conflicts=('reelo')
options=('!strip' '!debug')
source=('reelo-0.1.5-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/reelo/releases/download/v0.1.5/reelo-0.1.5-1-x86_64.pkg.tar.zst')
noextract=('reelo-0.1.5-1-x86_64.pkg.tar.zst')
sha256sums=('60af32b9eefc332e092f43a10ad72b86c4350dca364cd55853960db73f0815fe')

package() {
    bsdtar -xpf "$srcdir/reelo-0.1.5-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
}
