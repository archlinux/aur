# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of uqbit:
# the same files and dependencies, without compiling anything.

pkgname=uqbit-bin
pkgver=0.12.2
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/uqbit'
pkgdesc='uQ'\''s torrent app: a Qt Quick front-end for qBittorrent-nox that follows the uQ theme (prebuilt)'
license=('GPL-3.0-or-later')
depends=('qbittorrent-nox' 'qt6-base' 'qt6-declarative' 'qt6-svg' 'glibc' 'gcc-libs' 'zlib' 'hicolor-icon-theme')
optdepends=('qt6-wayland: run natively on Wayland' 'oysterav: scan finished downloads for viruses' 'clamav: scan finished downloads when oysterAV is not installed' 'python: search through search plugins' 'networkmanager: find the VPN for the kill switch (else by interface name)' 'uq: Torrents page in uQ Settings, bar icon and quick settings tile')
provides=('uqbit=0.12.2')
conflicts=('uqbit' 'uq<0.3.41')
options=('!strip' '!debug')
source=('uqbit-0.12.2-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/uqbit/releases/download/v0.12.2/uqbit-0.12.2-1-x86_64.pkg.tar.zst')
noextract=('uqbit-0.12.2-1-x86_64.pkg.tar.zst')
sha256sums=('fc84a9cfd7b8ae646423abf46bf3e89169741e3cdd3a4e2b9c74e948c53a977a')

package() {
    bsdtar -xpf "$srcdir/uqbit-0.12.2-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/uqbit" ] || mv "$pkgdir/usr/share/licenses/uqbit" "$pkgdir/usr/share/licenses/uqbit-bin"
}
