# Maintainer: Maverick <owsmyf@gmail.com>
#
# Client-only NoMachine Player (the standalone client formerly called
# NoMachine Enterprise Client; renamed upstream in 10.2.3). No server
# component, no systemd service, no nx user.
#
# The upstream tarball is a bootstrap archive: the real payload is in
# NX/etc/NX/player/packages/{nxrunner,nxplayer}.tar.gz. Instead of
# running upstream's nxinstall in a post-install script (which drops
# untracked files all over the system), this package merges those two
# sub-archives into /usr/NX -- upstream's default install root, which
# is also what PlayerRoot in the shipped player.cfg points at -- so
# every file is owned by pacman and uninstall is clean.

pkgname=nomachine-player
pkgver=10.3.10
_upstream_rel=1
pkgrel=2
pkgdesc="NoMachine Player - standalone remote desktop client (no server)"
arch=('x86_64')
url="https://www.nomachine.com/everybody/player"
license=('LicenseRef-NoMachine-EULA')
depends=('bash' 'glibc' 'gcc-libs' 'libx11')
provides=('nomachine-enterprise-client')
conflicts=('nomachine' 'nomachine-personal-edition'
           'nomachine-enterprise-client' 'nxclient' 'nxnode'
           'nxserver' 'nxmanager' 'nxwebplayer')
options=('!strip' '!debug')
install=nomachine-player.install
backup=('etc/NX/player/localhost/player.cfg')
source=("nomachine-player.desktop"
        "https://download.nomachine.com/download/${pkgver%.*}/Linux/${pkgname}_${pkgver}_${_upstream_rel}_x86_64.tar.gz")
sha256sums=('c6cb0728af5138f32e3630dd758e56ad74ddc61fda8c718636e482d299b3b562'
            'ffe85222121086bbb983d3ed9d371c7e402f377d91f2a3899294bda2565c9931')

package() {
    local _sub
    install -d "${pkgdir}/usr/NX"
    for _sub in nxrunner nxplayer; do
        tar -xzf "${srcdir}/NX/etc/NX/player/packages/${_sub}.tar.gz" \
            -C "${pkgdir}/usr" --no-same-owner
    done

    # Steps upstream's nxinstall would do after unpacking, done here
    # so the results stay pacman-owned:
    # - X11/XCB entry points are NoMachine's own shim libraries; the
    #   player finds them through LD_LIBRARY_PATH=/usr/NX/lib.
    ln -s libnxdixl.so "${pkgdir}/usr/NX/lib/libxcb.so.1"
    ln -s libnxdixl.so "${pkgdir}/usr/NX/lib/libX11.so.6"
    ln -s libnxdiex.so "${pkgdir}/usr/NX/lib/libXext.so.6"
    # - Bundled libstdc++ (GLIBCXX 3.4.28) is older than Arch's;
    #   upstream removes the symlink in that case, use the system's.
    rm -f "${pkgdir}/usr/NX/lib/libstdc++.so.6"
    # - Legacy nxfs variants are only for glibc < 2.24.
    rm -f "${pkgdir}/usr/NX/lib/libnxfs-legacy.so" \
          "${pkgdir}/usr/NX/bin/nxfs-legacy" \
          "${pkgdir}/usr/NX/bin/nxfsm-legacy"
    # - Shared-folder mount point used by the player.
    install -dm777 "${pkgdir}/media/nomachine"

    # System-wide player config (upstream sample, PlayerRoot=/usr/NX).
    install -Dm644 \
        "${srcdir}/NX/etc/NX/player/localhost/player.cfg.sample" \
        "${pkgdir}/etc/NX/player/localhost/player.cfg"

    # Launcher. Must exec the real path: upstream's nxplayer script
    # derives NX_SYSTEM from its own location, so a plain symlink in
    # /usr/bin would point it at /usr instead of /usr/NX.
    install -d "${pkgdir}/usr/bin"
    printf '#!/bin/sh\nexec /usr/NX/bin/nxplayer "$@"\n' \
        > "${pkgdir}/usr/bin/nomachine-player"
    chmod 755 "${pkgdir}/usr/bin/nomachine-player"

    install -Dm644 "${srcdir}/nomachine-player.desktop" \
        "${pkgdir}/usr/share/applications/nomachine-player.desktop"

    local _size
    for _size in 16x16 22x22 32x32 48x48; do
        install -Dm644 \
            "${pkgdir}/usr/NX/share/icons/${_size}/NoMachine-icon.png" \
            "${pkgdir}/usr/share/icons/hicolor/${_size}/apps/nomachine-player.png"
    done

    # License text, if upstream ships one in the payload.
    local _lic
    for _lic in "${pkgdir}/usr/NX"/{LICENSE*,COPYING*,EULA*}; do
        [ -f "${_lic}" ] && install -Dm644 "${_lic}" \
            "${pkgdir}/usr/share/licenses/${pkgname}/$(basename "${_lic}")"
    done
    return 0
}
