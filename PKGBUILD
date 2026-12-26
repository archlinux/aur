# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of scdr:
# the same files and dependencies, without compiling anything.

pkgbase=scdr-bin
pkgname=(scdr-bin scx-uq-bin)
pkgver=0.10.5
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/scdr'
pkgdesc='Process scheduling and priority daemon for EEVDF and sched_ext kernels (prebuilt)'
license=('MPL-2.0')
options=('!strip' '!debug')
source=('scdr-0.10.5-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/scdr/releases/download/v0.10.5/scdr-0.10.5-1-x86_64.pkg.tar.zst' 'scx-uq-0.10.5-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/scdr/releases/download/v0.10.5/scx-uq-0.10.5-1-x86_64.pkg.tar.zst')
noextract=("${source[@]%%::*}")
sha256sums=('41db921860e2be37d936700259843d13ce4dd42aad1f69f415e5b0af093395bb' '923f5fe6b5f882be1929e681eeeb0e9d34bdf0339f74053b0b6b3a3d5c00f91e')

package_scdr-bin() {
    pkgdesc='Process scheduling and priority daemon for EEVDF and sched_ext kernels (prebuilt)'
    license=('MPL-2.0')
    depends=('libgcc' 'glibc' 'dbus' 'systemd' 'scx-uq')
    optdepends=('pipewire: audio-client role (pw-dump)' 'gamemode: game role' 'power-profiles-daemon: per-power-profile roles' 'uq: the Scheduling page and bar widget in uQ' 'plasma-workspace: the SCDR panel widget in KDE Plasma' 'kquickcharts: live graphs in the Plasma panel widget' 'kcmutils: settings pages of the Plasma panel widget')
    provides=("scdr=$pkgver")
    conflicts=('scdr' 'uq<0.3.41')
    install='scdr-bin.install'
    bsdtar -xpf "$srcdir/${source[0]%%::*}" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/scdr" ] || mv "$pkgdir/usr/share/licenses/scdr" "$pkgdir/usr/share/licenses/scdr-bin"
}

package_scx-uq-bin() {
    pkgdesc='scx_uQ, uQ'\''s sched_ext scheduler: the focused app and short tasks first, builds wait (prebuilt)'
    license=('GPL-2.0-only')
    depends=('glibc' 'libbpf')
    optdepends=('scdr: runs it, switches its mode, and sends per-process and focus hints')
    provides=("scx-uq=$pkgver")
    conflicts=('scx-uq' 'uq<0.3.41')
    replaces=('scx-devbox')
    install='scx-uq-bin.install'
    bsdtar -xpf "$srcdir/${source[1]%%::*}" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/scx-uq" ] || mv "$pkgdir/usr/share/licenses/scx-uq" "$pkgdir/usr/share/licenses/scx-uq-bin"
}
