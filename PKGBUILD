# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of xzram:
# the same files and dependencies, without compiling anything.

pkgbase=xzram-bin
pkgname=(xzram-bin xzram-gui-bin)
pkgver=0.7.8
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/XZram'
pkgdesc='CLI, helper, and D-Bus daemon for Linux swap management (prebuilt)'
license=('GPL-3.0-or-later')
options=('!strip' '!debug')
source=('xzram-0.7.8-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/XZram/releases/download/v0.7.8/xzram-0.7.8-1-x86_64.pkg.tar.zst' 'xzram-gui-0.7.8-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/XZram/releases/download/v0.7.8/xzram-gui-0.7.8-1-x86_64.pkg.tar.zst')
noextract=('xzram-0.7.8-1-x86_64.pkg.tar.zst' 'xzram-gui-0.7.8-1-x86_64.pkg.tar.zst')
sha256sums=('56ece94eebba02bfe621728b6583f72dbba221e4786c054d14453819c7355e06' '4adcb615c96fa0e9d0b68f88b948091fdbb8c8628e5a3846e5c38997e9e1dc88')

package_xzram-bin() {
    pkgdesc='CLI, helper, and D-Bus daemon for Linux swap management (prebuilt)'
    license=('GPL-3.0-or-later')
    depends=('polkit' 'systemd' 'util-linux')
    optdepends=('zram-generator: zram swap via zram-generator' 'btrfs-progs: swapfiles on btrfs' 'xzram-gui: Qt6 desktop GUI' 'uq: the Memory and swap page in uQ Settings')
    provides=('xzram=0.7.8')
    conflicts=('xzram' 'uq<0.3.41')
    install='xzram-bin.install'
    bsdtar -xpf "$srcdir/xzram-0.7.8-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
}

package_xzram-gui-bin() {
    pkgdesc='Qt6 GUI for XZram swap management (prebuilt)'
    license=('GPL-3.0-or-later')
    depends=('xzram=0.7.8-1' 'qt6-base' 'hicolor-icon-theme')
    provides=('xzram-gui=0.7.8')
    conflicts=('xzram-gui' 'uq<0.3.41')
    bsdtar -xpf "$srcdir/xzram-gui-0.7.8-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
}
