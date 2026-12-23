# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of scdr:
# the same files and dependencies, without compiling anything.

pkgbase=scdr-bin
pkgname=(scdr-bin scx-uq-bin)
pkgver=0.10.3
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/scdr'
pkgdesc='Process scheduling and priority daemon for EEVDF and sched_ext kernels (prebuilt)'
license=('MPL-2.0')
options=('!strip' '!debug')
source=('scdr-0.10.3-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/scdr/releases/download/v0.10.3/scdr-0.10.3-1-x86_64.pkg.tar.zst' 'scx-uq-0.10.3-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/scdr/releases/download/v0.10.3/scx-uq-0.10.3-1-x86_64.pkg.tar.zst')
noextract=('scdr-0.10.3-1-x86_64.pkg.tar.zst' 'scx-uq-0.10.3-1-x86_64.pkg.tar.zst')
sha256sums=('14d81e5d185906e9188204c4f52401f06cfeee114491372aefbfc8efef7ad14a' '870fbe4d3afb1efef39277a94012ef32f309cafa0b6f48cb2225e5d95cff1858')

package_scdr-bin() {
    pkgdesc='Process scheduling and priority daemon for EEVDF and sched_ext kernels (prebuilt)'
    license=('MPL-2.0')
    depends=('libgcc' 'glibc' 'dbus' 'systemd' 'scx-uq')
    optdepends=('pipewire: audio-client role (pw-dump)' 'gamemode: game role' 'power-profiles-daemon: per-power-profile roles' 'uq: the Scheduling page and bar widget in uQ' 'plasma-workspace: the SCDR panel widget in KDE Plasma' 'kquickcharts: live graphs in the Plasma panel widget' 'kcmutils: settings pages of the Plasma panel widget')
    provides=('scdr=0.10.3')
    conflicts=('scdr' 'uq<0.3.41')
    install='scdr-bin.install'
    bsdtar -xpf "$srcdir/scdr-0.10.3-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/scdr" ] || mv "$pkgdir/usr/share/licenses/scdr" "$pkgdir/usr/share/licenses/scdr-bin"
}

package_scx-uq-bin() {
    pkgdesc='scx_uQ, uQ'\''s sched_ext scheduler: the focused app and short tasks first, builds wait (prebuilt)'
    license=('GPL-2.0-only')
    depends=('glibc' 'libbpf')
    optdepends=('scdr: runs it, switches its mode, and sends per-process and focus hints')
    provides=('scx-uq=0.10.3')
    conflicts=('scx-uq' 'uq<0.3.41')
    replaces=('scx-devbox')
    install='scx-uq-bin.install'
    bsdtar -xpf "$srcdir/scx-uq-0.10.3-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/scx-uq" ] || mv "$pkgdir/usr/share/licenses/scx-uq" "$pkgdir/usr/share/licenses/scx-uq-bin"
}
