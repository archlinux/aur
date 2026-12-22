# Maintainer: Pyrotiger <65628850+pyrotiger@users.noreply.github.com>

pkgbase=x3d-toggle
pkgname=(
    'x3d-toggle'
    'x3d-toggle-dev'
    'x3d-toggle-web'
    'x3d-toggle-gtk4'
    'x3d-toggle-qt6'
    'x3d-toggle-plasmoid'
)
pkgver=2.2.0
pkgrel=1
arch=('x86_64')
url="https://github.com/X3D-Toggle/x3d-toggle"
license=('GPL-3.0-or-later')
makedepends=(
    'bpf'
    'clang'
    'cmake'
    'go'
    'glib2-devel'
    'gtk4'
    'kirigami'
    'layer-shell-qt'
    'libadwaita'
    'libbpf'
    'libplasma'
    'llvm'
    'make'
    'openssl'
    'pkgconf'
    'plasma-workspace'
    'qt6-base'
    'qt6-declarative'
    'qt6-svg'
)
# Runtime binaries are built with explicit PIE/RELRO flags. Keep LTO disabled
# because the embedded libbpf skeleton is verified as part of the build graph.
options=('!strip' '!lto')

source=("${pkgbase}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('3682f863a18cbdd6b021b35f12364c52979b5ed186dd5f407ea943eabd83656f')

build() {
    cd "${srcdir}/${pkgbase}-${pkgver}"

    mkdir -p bin build
    env -u CFLAGS -u CPPFLAGS -u LDFLAGS \
        make framework WITH_DEV=0
    env -u CFLAGS -u CPPFLAGS -u LDFLAGS \
        make build SKIP_FRAMEWORK=1 WITH_DEV=0
    env -u CFLAGS -u CPPFLAGS -u LDFLAGS \
        make gtk qt6 kdialog plasmoid web SKIP_FRAMEWORK=1 WITH_DEV=0
}

package_x3d-toggle() {
    pkgdesc='AMD Ryzen X3D V-Cache optimizer runtime service and CLI with XUI'
    depends=('glibc' 'hicolor-icon-theme' 'libbpf' 'openssl' 'systemd-libs')
    optdepends=(
        'x3d-toggle-dev: developer audit and debug observer payload'
        'x3d-toggle-web: HTTPS remote UI'
        'x3d-toggle-gtk4: GTK4/libadwaita dashboard with Zenity'
        'x3d-toggle-qt6: Qt6 dashboard with KDialog and native SNI'
        'x3d-toggle-plasmoid: optional native KDE Plasma 6 system tray applet'
        'polkit: interactive authorization for dangerous IPC classes'
        'ethtool: NIC IRQ coalescing inspection'
        'gzip: diagnostic session log archiving'
    )
    provides=('x3d-toggle-common')
    conflicts=('x3d-toggle-common')
    replaces=('x3d-toggle-common')
    backup=(
        'etc/x3d-toggle.d/settings.conf'
        'etc/x3d-toggle.d/games.conf'
        'etc/x3d-toggle.d/irq.conf'
        'etc/x3d-toggle.d/networking.conf'
        'etc/x3d-toggle.d/advanced.conf'
        'etc/x3d-toggle.d/runtime.conf'
    )
    install='x3d-toggle.install'

    cd "${srcdir}/${pkgbase}-${pkgver}"
    env -u CFLAGS -u CPPFLAGS -u LDFLAGS make install-base \
        DESTDIR="${pkgdir}" \
        USR=/usr \
        SKIP_FRAMEWORK=1 \
        WITH_DEV=0
    strip "${pkgdir}/usr/bin/x3d-toggle" \
        "${pkgdir}/usr/bin/x3d-toggle-runtime" \
        "${pkgdir}/usr/bin/x3d-toggle-run"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

package_x3d-toggle-dev() {
    pkgdesc='Developer toolsets and bounded debug observer for X3D Toggle'
    arch=('any')
    depends=("x3d-toggle=${pkgver}-${pkgrel}")
    optdepends=(
        'bear: Clang-Tidy compile database generation'
        'clang: C/C++ compiler diagnostics'
        'cppcheck: static C analysis'
        'shellcheck: shell script analysis'
        'valgrind: memory and descriptor leak checks'
    )

    cd "${srcdir}/${pkgbase}-${pkgver}"
    env -u CFLAGS -u CPPFLAGS -u LDFLAGS make install-dev \
        DESTDIR="${pkgdir}" \
        USR=/usr \
        WITH_DEV=0
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

package_x3d-toggle-web() {
    pkgdesc='HTTPS remote UI for the embedded X3D Toggle backend'
    install='x3d-toggle-web.install'
    depends=("x3d-toggle=${pkgver}-${pkgrel}" 'openssl')
    optdepends=(
        'x3d-toggle-gtk4: native GTK4 dashboard'
        'x3d-toggle-qt6: native Qt6 dashboard'
    )

    cd "${srcdir}/${pkgbase}-${pkgver}"
    env -u CFLAGS -u CPPFLAGS -u LDFLAGS make install-web \
        DESTDIR="${pkgdir}" \
        USR=/usr \
        SKIP_FRAMEWORK=1 \
        WITH_DEV=0
    strip "${pkgdir}/usr/bin/x3d-toggle-web"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

package_x3d-toggle-gtk4() {
    pkgdesc='GTK4/libadwaita dashboard and native Zenity control panel for X3D Toggle'
    depends=(
        "x3d-toggle=${pkgver}-${pkgrel}"
        'gtk4'
        'libadwaita'
    )
    optdepends=(
        'lact: AMD GPU clocks, voltages, power limits, and fan curves'
        'corectrl: application-specific AMD GPU performance profiles'
        'y-cruncher: optional integrated CPU/RAM stress and Pi benchmark runner'
    )
    provides=('x3d-toggle-ux' 'x3d-toggle-gui')
    conflicts=('x3d-toggle-gtk')
    replaces=('x3d-toggle-gtk')

    cd "${srcdir}/${pkgbase}-${pkgver}"
    env -u CFLAGS -u CPPFLAGS -u LDFLAGS make install-gtk4 \
        DESTDIR="${pkgdir}" \
        USR=/usr \
        SKIP_FRAMEWORK=1 \
        WITH_DEV=0
    strip "${pkgdir}/usr/bin/x3d-toggle-gtk4" \
        "${pkgdir}/usr/bin/x3d-toggle-zenity"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

package_x3d-toggle-qt6() {
    pkgdesc='Qt6 dashboard, KDialog, and native StatusNotifierItem tray for X3D Toggle'
    depends=(
        "x3d-toggle=${pkgver}-${pkgrel}"
        'layer-shell-qt'
        'qt6-base'
        'qt6-svg'
    )
    optdepends=(
        'x3d-toggle-plasmoid: native KDE Plasma 6 system tray applet'
        'lact: AMD GPU clocks, voltages, power limits, and fan curves'
        'corectrl: application-specific AMD GPU performance profiles'
        'kdialog: interactive KDE KDialog control panel (x3d-toggle-kdialog)'
        'y-cruncher: optional integrated CPU/RAM stress and Pi benchmark runner'
    )
    provides=('x3d-toggle-ux' 'x3d-toggle-gui')
    conflicts=()
    replaces=()

    cd "${srcdir}/${pkgbase}-${pkgver}"
    env -u CFLAGS -u CPPFLAGS -u LDFLAGS make install-qt6 \
        DESTDIR="${pkgdir}" \
        USR=/usr \
        SKIP_FRAMEWORK=1 \
        WITH_DEV=0
    strip "${pkgdir}/usr/bin/x3d-toggle-qt6" \
        "${pkgdir}/usr/bin/x3d-toggle-kdialog" \
        "${pkgdir}/usr/bin/x3d-sni"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

package_x3d-toggle-plasmoid() {
    pkgdesc='Optional native KDE Plasma 6 system tray Plasmoid for X3D Toggle'
    depends=(
        "x3d-toggle=${pkgver}-${pkgrel}"
        'kirigami'
        'libplasma'
        'qt6-declarative'
    )
    optdepends=(
        'x3d-toggle-qt6: native Qt6 full dashboard launched from the Plasmoid'
        'x3d-toggle-gtk4: native GTK4 full dashboard launched from the Plasmoid'
    )

    cd "${srcdir}/${pkgbase}-${pkgver}"
    env -u CFLAGS -u CPPFLAGS -u LDFLAGS make install-plasmoid \
        DESTDIR="${pkgdir}" \
        USR=/usr \
        SKIP_FRAMEWORK=1 \
        WITH_DEV=0
    strip "${pkgdir}/usr/lib/qt6/qml/org/x3dtoggle/ipc/libx3dtoggle_ipc_plugin.so"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
