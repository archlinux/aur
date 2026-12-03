# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of hauler:
# the same files and dependencies, without compiling anything.

pkgname=hauler-bin
pkgver=0.2.5
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/hauler'
pkgdesc='Fast, resumable download manager: segmented engine, systemd daemon and Kirigami app (prebuilt)'
license=('GPL-3.0-or-later' 'MIT OR Apache-2.0')
depends=('libgcc' 'libstdc++' 'glibc' 'qt6-base' 'qt6-declarative' 'kirigami' 'kitemmodels' 'qqc2-desktop-style')
optdepends=('uq: Downloads widget in the bar, "Download with hauler" in look=see>do_ and the Downloads page in Settings')
provides=('hauler=0.2.5')
conflicts=('hauler')
options=('!strip' '!debug')
source=('hauler-0.2.5-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/hauler/releases/download/v0.2.5/hauler-0.2.5-1-x86_64.pkg.tar.zst')
noextract=('hauler-0.2.5-1-x86_64.pkg.tar.zst')
sha256sums=('ace4c1c26e1758b6f4e0b53684e6798a7c3da8b811b72f6c7db791706e5884ed')

package() {
    bsdtar -xpf "$srcdir/hauler-0.2.5-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
}
