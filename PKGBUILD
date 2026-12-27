# Maintainer: jinzhongjia <mail@nvimer.org>

pkgname=paseo-bin
pkgver=0.22.4
pkgrel=2
pkgdesc="One interface for all your Claude Code, Codex and OpenCode agents (Electron desktop app)"
arch=('x86_64')
url="https://paseo.sh"
_github_url="https://github.com/getpaseo/paseo"
license=('Apache-2.0')
depends=(
    'alsa-lib'
    'at-spi2-core'
    'cairo'
    'dbus'
    'expat'
    'libgcc' 'libstdc++'
    'git'
    'glib2'
    'glibc'
    'gtk3'
    'hicolor-icon-theme'
    'libcups'
    'libx11'
    'libxcb'
    'libxcomposite'
    'libxdamage'
    'libxext'
    'libxfixes'
    'libxkbcommon'
    'libxrandr'
    'mesa'
    'nspr'
    'nss'
    'pango'
)
provides=("paseo=${pkgver}")
conflicts=('paseo' 'paseo-desktop-bin' 'paseo-appimage')
options=('!strip' '!debug')
install=paseo-bin.install
source=(
    "${pkgname}-${pkgver}.tar.gz::${_github_url}/releases/download/v${pkgver}/Paseo-${pkgver}-x64.tar.gz"
    "LICENSE-${pkgver}::https://raw.githubusercontent.com/getpaseo/paseo/v${pkgver}/LICENSE"
    'paseo.desktop'
    'paseo.sh'
    'paseo.service'
    'paseo-daemon-session.sh'
)
sha256sums=('f39eb1b319fe3b7f80d27c60b959563c74ab0c778d3f77fef2b019a2524e4570'
            '79d5aedce6aa0adc547336dc1bd34c5cc9308ba110fac7079ed97515ee573ad3'
            '2408b40f5551c3a090947aaeb2749a2784a0d3bded661a4ca28191cb17913af8'
            '635acff5ec0bcce1b9dd5aa373cb1d043b29022bb6918325f8db7304c8828af9'
            'df0d01b98ac405c5c25edbb91d61bb9e05355a57e0e652e00823d6331618d686'
            'd13f85ef7dd5640e56717b5e6fbd0a6f73fdac9e62dc9c6560ef57638a5af217')

package() {
    local _src="${srcdir}/Paseo-${pkgver}-x64"

    install -d "${pkgdir}/opt/Paseo"
    cp -a --no-preserve=ownership "${_src}"/. "${pkgdir}/opt/Paseo/"
    # Keep the bundled Chromium sandbox usable without --no-sandbox.
    chmod 4755 "${pkgdir}/opt/Paseo/chrome-sandbox"

    # /usr/bin/paseo is the CLI, as in upstream's .deb/RPM/tarball installs:
    # the bundled shim runs the app binary as Node. Starting the Electron app
    # for CLI calls made its single-instance handler swallow commands whose
    # argument is an existing directory (`paseo plugin add <dir>` exited 0
    # without doing anything). The GUI gets its own launcher.
    install -d "${pkgdir}/usr/bin"
    ln -s ../../opt/Paseo/resources/bin/paseo "${pkgdir}/usr/bin/paseo"
    install -Dm755 "${srcdir}/paseo.sh" "${pkgdir}/usr/bin/paseo-desktop"

    install -Dm644 "${srcdir}/paseo.desktop" \
        "${pkgdir}/usr/share/applications/paseo.desktop"

    # Session-scoped daemon launcher (bundled ELECTRON_RUN_AS_NODE CLI entry at
    # /opt/Paseo/resources/bin/paseo, full login-shell env) and the static user
    # unit that runs it. Started via XDG autostart, not enabled — see
    # paseo-bin.install.
    install -Dm755 "${srcdir}/paseo-daemon-session.sh" \
        "${pkgdir}/usr/bin/paseo-daemon-session"

    install -Dm644 "${srcdir}/paseo.service" \
        "${pkgdir}/usr/lib/systemd/user/paseo.service"

    install -Dm644 "${_src}/resources/app-dist/pwa-icon-192.png" \
        "${pkgdir}/usr/share/icons/hicolor/192x192/apps/paseo.png"
    install -Dm644 "${_src}/resources/app-dist/pwa-icon-512.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/paseo.png"

    install -Dm644 "${_src}/LICENSE.electron.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
