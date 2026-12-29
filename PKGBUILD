# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of xzram:
# the same files and dependencies, without compiling anything.

pkgbase=xzram-bin
pkgname=(xzram-bin xzram-gui-bin)
pkgver=0.7.20
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/XZram'
pkgdesc='CLI, helper, and D-Bus daemon for Linux swap management (prebuilt)'
license=('GPL-3.0-or-later')
options=('!strip' '!debug')
source=('xzram-0.7.20-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/XZram/releases/download/v0.7.20/xzram-0.7.20-1-x86_64.pkg.tar.zst' 'xzram-gui-0.7.20-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/XZram/releases/download/v0.7.20/xzram-gui-0.7.20-1-x86_64.pkg.tar.zst')
noextract=("${source[@]%%::*}")
sha256sums=('2b74ad8477784ad110f4140ae8b7652b17433a361876b4fb0882fb19756cfbb7' 'f269c20b24e8cb01574dbcdba5f7640608dad893c1e9ce61d8a1ad95119fd885')

package_xzram-bin() {
    pkgdesc='CLI, helper, and D-Bus daemon for Linux swap management (prebuilt)'
    license=('GPL-3.0-or-later')
    depends=('polkit' 'systemd' 'util-linux')
    optdepends=('zram-generator: zram swap via zram-generator' 'btrfs-progs: swapfiles on btrfs' 'xzram-gui: Qt6 desktop GUI' 'uq: the Memory and swap page in uQ Settings')
    provides=("xzram=$pkgver")
    conflicts=('xzram' 'uq<0.3.41')
    install='xzram-bin.install'
    bsdtar -xpf "$srcdir/${source[0]%%::*}" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/xzram" ] || mv "$pkgdir/usr/share/licenses/xzram" "$pkgdir/usr/share/licenses/xzram-bin"
}

package_xzram-gui-bin() {
    pkgdesc='Qt6 GUI for XZram swap management (prebuilt)'
    license=('GPL-3.0-or-later')
    depends=("xzram=$pkgver" 'qt6-base' 'hicolor-icon-theme')
    provides=("xzram-gui=$pkgver")
    conflicts=('xzram-gui' 'uq<0.3.41')
    bsdtar -xpf "$srcdir/${source[1]%%::*}" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/xzram-gui" ] || mv "$pkgdir/usr/share/licenses/xzram-gui" "$pkgdir/usr/share/licenses/xzram-gui-bin"
}
