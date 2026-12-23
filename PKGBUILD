# Maintainer: Papa Gaye <papagaye744@gmail.com>

pkgname=cabin-browser-bin
pkgver=0.19.3
pkgrel=1
pkgdesc="Open-source, local-first fingerprint browser for isolated profiles and AI-assisted workflows"
arch=('x86_64')
url="https://github.com/OliverWalker1122/Cabin"
license=('AGPL-3.0-only')
depends=(
    'gtk3'
    'libnotify'
    'nss'
    'libxss'
    'libxtst'
    'xdg-utils'
    'at-spi2-core'
    'util-linux-libs'
    'libsecret'
)
optdepends=('libappindicator-gtk3: system tray icon support')
provides=('cabin-browser')
conflicts=('cabin-browser')
options=('!strip')
source_x86_64=("https://github.com/OliverWalker1122/Cabin/releases/download/v${pkgver}/cabin_${pkgver}_amd64.deb")
sha256sums_x86_64=('4f09a726bce32b5d78a27b8e70ccf9b7018d6cfb37f5286ed2108954b220abb1')

package() {
    cd "${srcdir}"

    bsdtar -xf "cabin_${pkgver}_amd64.deb"
    bsdtar --no-same-owner -xf data.tar.xz -C "${pkgdir}"

    mv "${pkgdir}/opt/Cabin" "${pkgdir}/opt/cabin-browser"
    rm -f "${pkgdir}/usr/share/applications/cabin.desktop"

    install -Dm644 "${pkgdir}/usr/share/icons/hicolor/512x512/apps/cabin.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/cabin-browser.png"
    rm -f "${pkgdir}/usr/share/icons/hicolor/512x512/apps/cabin.png"

    if [[ -f "${pkgdir}/usr/share/doc/cabin/changelog.gz" ]]; then
        install -Dm644 "${pkgdir}/usr/share/doc/cabin/changelog.gz" \
            "${pkgdir}/usr/share/doc/cabin-browser/changelog.gz"
    fi
    rm -rf "${pkgdir}/usr/share/doc/cabin"

    install -dm755 "${pkgdir}/usr/bin"
    ln -s /opt/cabin-browser/cabin "${pkgdir}/usr/bin/cabin-browser"

    chmod 0755 "${pkgdir}/opt/cabin-browser/chrome-sandbox"

    install -dm755 "${pkgdir}/usr/share/applications"
    cat > "${pkgdir}/usr/share/applications/cabin-browser.desktop" <<'EOF'
[Desktop Entry]
Name=Cabin
Comment=Open-source, local-first fingerprint browser for isolated profiles and AI-assisted workflows
Exec=/usr/bin/cabin-browser %U
TryExec=/opt/cabin-browser/cabin
Icon=cabin-browser
Terminal=false
Type=Application
Categories=Utility;Network;
StartupWMClass=Cabin
EOF
}
