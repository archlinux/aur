# Maintainer: devome <evinedeng@hotmail.com>

_reponame="Agent2API"
pkgbase="${_reponame,,}"
pkgname=("${pkgbase}-server" "${pkgbase}-desktop")
pkgver=3.7.10
pkgrel=1
pkgdesc="Local AI routing gateway with Agent client takeover"
arch=('x86_64' 'aarch64')
url="https://github.com/aimod-cc/${_reponame}"
license=('AGPL-3.0-only')
makedepends=('cargo' 'gtk3' 'libayatana-appindicator' 'librsvg' 'openssl' 'webkit2gtk-4.1' 'xdotool')
source=("${pkgbase}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        "${pkgbase}.service"
        "${pkgbase}-user.service"
        "${pkgbase}.sysusers"
        "${pkgbase}.desktop")
sha256sums=('dca9b2a117a7cb8aa0867d60b19647388e1e0b6bad8a490dc7dd4a3e500b8ba4'
            '0bb2bbc05c3b00e3d81aa390bda22abce45f18ba4588660a65674a9a4b1c6076'
            '5fef97ef316fc2881328735180fc99e18d23dd0e5948cc8d75b107f2c0e748ce'
            '486d304a714cc0770781265c53264f6d5b1aba269dfd43855e63968db35dd2a2'
            'c1f39310b7988e3c20c851ee307f7f0e343715a11ebe2af2c764e941c4fe1b89')
prepare() {
    # System environment file: upstream template listening on loopback.
    sed 's|^AGENT2API_HOST=0\.0\.0\.0$|AGENT2API_HOST=127.0.0.1|' \
        "${_reponame}-${pkgver}/packaging/linux/agent2api.env.example" > "${pkgbase}.env"
    # User environment file: same, with AGENT2API_PROXY_HOME value cleared and
    # commented out so the gateway falls back to ~/.agent2api.
    sed 's|^AGENT2API_PROXY_HOME=.*|#AGENT2API_PROXY_HOME=|' \
        "${pkgbase}.env" > "${pkgbase}-user.env"

    cd "${_reponame}-${pkgver}/desktop-tauri/src-tauri"
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    cd "${_reponame}-${pkgver}/desktop-tauri/src-tauri"
    cargo build --release --frozen --locked -p "${pkgbase}-server" --bin "${pkgbase}-server"
    cargo build --release --frozen --locked
}

package_agent2api-server() {
    pkgdesc+=" (headless server)"
    depends=('glibc' 'libgcc')
    backup=("etc/conf.d/${pkgbase}")

    cd "${_reponame}-${pkgver}"
    install -Dm755 "target/release/${pkgname}"  "${pkgdir}/usr/bin/${pkgname}"
    install -Dm644 "../${pkgbase}.service"      "${pkgdir}/usr/lib/systemd/system/${pkgbase}.service"
    install -Dm644 "../${pkgbase}-user.service" "${pkgdir}/usr/lib/systemd/user/${pkgbase}.service"
    install -Dm644 "../${pkgbase}.sysusers"     "${pkgdir}/usr/lib/sysusers.d/${pkgbase}.conf"
    install -Dm644 "../${pkgbase}.env"          "${pkgdir}/etc/conf.d/${pkgbase}"
    install -Dm644 "../${pkgbase}-user.env"     "${pkgdir}/usr/share/doc/${pkgbase}/agent2api.env.example"
    install -Dm644 LICENSE                      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 licenses/magpie-MIT          "${pkgdir}/usr/share/licenses/${pkgname}/vendor/magpie-MIT"
    install -Dm644 licenses/ICONS_SOURCE.json   "${pkgdir}/usr/share/licenses/${pkgname}/vendor/ICONS_SOURCE.json"
    install -Dm644 README.md                    "${pkgdir}/usr/share/doc/${pkgname}/README.md"

    install -d "${pkgdir}/usr/share/${pkgbase}"
    cp -r "desktop-tauri/ui" "${pkgdir}/usr/share/${pkgbase}/ui"
}

package_agent2api-desktop() {
    pkgdesc+=" (desktop app)"
    depends=('gtk3' 'libayatana-appindicator' 'libsoup3' 'webkit2gtk-4.1')

    cd "${_reponame}-${pkgver}"
    install -Dm755 "target/release/workbuddy-proxy-desktop"       "${pkgdir}/usr/bin/${pkgname}"
    install -Dm644 "${srcdir}/${pkgbase}.desktop"                 "${pkgdir}/usr/share/applications/${pkgbase}.desktop"
    install -Dm644 "desktop-tauri/src-tauri/icons/32x32.png"      "${pkgdir}/usr/share/icons/hicolor/32x32/apps/${pkgbase}.png"
    install -Dm644 "desktop-tauri/src-tauri/icons/64x64.png"      "${pkgdir}/usr/share/icons/hicolor/64x64/apps/${pkgbase}.png"
    install -Dm644 "desktop-tauri/src-tauri/icons/128x128.png"    "${pkgdir}/usr/share/icons/hicolor/128x128/apps/${pkgbase}.png"
    install -Dm644 "desktop-tauri/src-tauri/icons/128x128@2x.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${pkgbase}.png"
    install -Dm644 "desktop-tauri/src-tauri/icons/icon.png"       "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgbase}.png"
    install -Dm644 LICENSE                                        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 licenses/magpie-MIT                            "${pkgdir}/usr/share/licenses/${pkgname}/vendor/magpie-MIT"
    install -Dm644 licenses/ICONS_SOURCE.json                     "${pkgdir}/usr/share/licenses/${pkgname}/vendor/ICONS_SOURCE.json"
    install -Dm644 README.md                                      "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
