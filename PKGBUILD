# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of scdr:
# the same files and dependencies, without compiling anything.

pkgbase=scdr-bin
pkgname=(scdr-bin scx-devbox-bin)
pkgver=0.7.0
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/scdr'
pkgdesc='Process scheduling and priority daemon for EEVDF and sched_ext kernels (prebuilt)'
license=('MPL-2.0')
options=('!strip' '!debug')
source=('scdr-0.7.0-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/scdr/releases/download/v0.7.0/scdr-0.7.0-1-x86_64.pkg.tar.zst' 'scx-devbox-0.7.0-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/scdr/releases/download/v0.7.0/scx-devbox-0.7.0-1-x86_64.pkg.tar.zst')
noextract=('scdr-0.7.0-1-x86_64.pkg.tar.zst' 'scx-devbox-0.7.0-1-x86_64.pkg.tar.zst')
sha256sums=('c63b5654d6be98ba7534cb109c636c726dadf8d6de42d586553dd2dc75ec18e8' '581b438ea9d0248a969d0b185e236d33fc7e952e55a77f8b91ac51fd87135cbb')

package_scdr-bin() {
    pkgdesc='Process scheduling and priority daemon for EEVDF and sched_ext kernels (prebuilt)'
    license=('MPL-2.0')
    depends=('libgcc' 'glibc' 'dbus' 'systemd')
    optdepends=('scx-scheds: sched_ext schedulers ([sched_ext])' 'scx-tools: scx_loader, which scdr drives ([sched_ext])' 'scx-devbox: sched_ext scheduler that follows scdr profiles' 'pipewire: audio-client role (pw-dump)' 'gamemode: game role' 'power-profiles-daemon: per-power-profile roles' 'uq: the Scheduling page and bar widget in uQ' 'plasma-workspace: the SCDR panel widget in KDE Plasma' 'kquickcharts: live graphs in the Plasma panel widget' 'kcmutils: settings pages of the Plasma panel widget')
    provides=('scdr=0.7.0')
    conflicts=('scdr' 'uq<0.3.41')
    install='scdr-bin.install'
    bsdtar -xpf "$srcdir/scdr-0.7.0-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/scdr" ] || mv "$pkgdir/usr/share/licenses/scdr" "$pkgdir/usr/share/licenses/scdr-bin"
}

package_scx-devbox-bin() {
    pkgdesc='sched_ext scheduler for low-end machines doing development with LLM agent apps (prebuilt)'
    license=('GPL-2.0-only')
    depends=('glibc' 'libbpf')
    optdepends=('scdr: per-process hints (batch builds, latency slices, nice) and focus hints')
    provides=('scx-devbox=0.7.0')
    conflicts=('scx-devbox' 'uq<0.3.41')
    install='scx-devbox-bin.install'
    bsdtar -xpf "$srcdir/scx-devbox-0.7.0-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/scx-devbox" ] || mv "$pkgdir/usr/share/licenses/scx-devbox" "$pkgdir/usr/share/licenses/scx-devbox-bin"
}
