# Maintainer: Nathan Chere <aur@nathanchere.com.au>
pkgname=grayjay-bin
pkgver=25
pkgrel=1
pkgdesc="Grayjay Desktop - follow creators, not platforms (privacy- and freedom-respecting client for YouTube, Rumble, Twitch, Spotify etc)"
arch=('x86_64')
url="https://grayjay.app/desktop/"
license=('custom:FUTO-SFL-1.1')
depends=('gtk3' 'libnotify' 'nss' 'libxss' 'libxtst' 'xdg-utils' 'at-spi2-core' 'libsecret' 'libappindicator-gtk3')
provides=('grayjay')
conflicts=('grayjay' 'grayjay-git')
options=(!strip)
install=grayjay-bin.install
_filename="Grayjay.Desktop-linux-x64-v${pkgver}"
source=("${_filename}.zip::https://updater.grayjay.app/Apps/Grayjay.Desktop/${pkgver}/${_filename}.zip"
        "Grayjay-${pkgver}-LICENSE.md::https://raw.githubusercontent.com/futo-org/Grayjay.Desktop/5cd07f79a7c9f64cd5eca174bdae36b04d1064c9/LICENSE.md")
sha256sums=('18ccf42faaa11f9752d7613ad89c3fe80c5afdf0402814221a0e166ea2e54e6b'
            '4d8522558ced82190b4b7e2d86d0955e4dc910d0fbb8eb2f01eed7cacd4f94ef')

package() {
    cd "${srcdir}/${_filename}"

    # Create necessary directories
    install -dm755 "${pkgdir}/usr/share/grayjay"
    install -dm755 "${pkgdir}/usr/bin"
    install -dm755 "${pkgdir}/usr/share/applications"
    install -dm755 "${pkgdir}/usr/share/icons/hicolor/512x512/apps"

    cat > "${pkgdir}/usr/bin/grayjay" << 'EOF'
#!/bin/sh
cd /usr/share/grayjay || exit 1
exec ./Grayjay "$@"
EOF
    chmod 755 "${pkgdir}/usr/bin/grayjay"

    cp -a . "${pkgdir}/usr/share/grayjay/"
    # Keep user data outside the install and updates under pacman's control.
    rm -f "${pkgdir}/usr/share/grayjay/"{Portable,FUTO.Updater.Client,UpdaterConfig.json,UpdaterOSConfig.json,UpdaterVersion.json}
    install -Dm644 "${srcdir}/Grayjay-${pkgver}-LICENSE.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"

    # Create desktop entry
    cat > "${pkgdir}/usr/share/applications/grayjay.desktop" << EOF
[Desktop Entry]
Name=Grayjay
Comment=Privacy-respecting client for YouTube, Rumble, Twitch, Spotify etc
Exec=/usr/bin/grayjay
Icon=grayjay
Terminal=false
Type=Application
Categories=Network;Video;AudioVideo;
EOF

    # Install icon
    install -Dm644 "grayjay.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/grayjay.png"
}
