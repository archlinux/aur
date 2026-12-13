# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of scdr:
# the same files and dependencies, without compiling anything.

pkgbase=scdr-bin
pkgname=(scdr-bin scx-devbox-bin)
pkgver=0.9.0
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/scdr'
pkgdesc='Process scheduling and priority daemon for EEVDF and sched_ext kernels (prebuilt)'
license=('MPL-2.0')
options=('!strip' '!debug')
source=('scdr-0.9.0-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/scdr/releases/download/v0.9.0/scdr-0.9.0-1-x86_64.pkg.tar.zst' 'scx-devbox-0.9.0-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/scdr/releases/download/v0.9.0/scx-devbox-0.9.0-1-x86_64.pkg.tar.zst')
noextract=('scdr-0.9.0-1-x86_64.pkg.tar.zst' 'scx-devbox-0.9.0-1-x86_64.pkg.tar.zst')
sha256sums=('06d17876571ea7bbe7e2db4f7f1fa146764b403a05e44b6908522238a6c3604d' '2c486ea4824b8c13701263920efcd9f3288a7b8f474a6114bd857994b24f118f')

package_scdr-bin() {
    pkgdesc='Process scheduling and priority daemon for EEVDF and sched_ext kernels (prebuilt)'
    license=('MPL-2.0')
    depends=('libgcc' 'glibc' 'dbus' 'systemd' 'scx-devbox')
    optdepends=('pipewire: audio-client role (pw-dump)' 'gamemode: game role' 'power-profiles-daemon: per-power-profile roles' 'uq: the Scheduling page and bar widget in uQ' 'plasma-workspace: the SCDR panel widget in KDE Plasma' 'kquickcharts: live graphs in the Plasma panel widget' 'kcmutils: settings pages of the Plasma panel widget')
    provides=('scdr=0.9.0')
    conflicts=('scdr' 'uq<0.3.41')
    install='scdr-bin.install'
    bsdtar -xpf "$srcdir/scdr-0.9.0-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/scdr" ] || mv "$pkgdir/usr/share/licenses/scdr" "$pkgdir/usr/share/licenses/scdr-bin"
}

package_scx-devbox-bin() {
    pkgdesc='sched_ext scheduler for low-end machines doing development with LLM agent apps (prebuilt)'
    license=('GPL-2.0-only')
    depends=('glibc' 'libbpf')
    optdepends=('scdr: runs it, switches its mode, and sends per-process and focus hints')
    provides=('scx-devbox=0.9.0')
    conflicts=('scx-devbox' 'uq<0.3.41')
    install='scx-devbox-bin.install'
    bsdtar -xpf "$srcdir/scx-devbox-0.9.0-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/scx-devbox" ] || mv "$pkgdir/usr/share/licenses/scx-devbox" "$pkgdir/usr/share/licenses/scx-devbox-bin"
}
