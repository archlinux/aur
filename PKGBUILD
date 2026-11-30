pkgname=bitchord-desktop-bin
pkgver=1.10.2beta1
pkgrel=1
pkgdesc="Aesthetic YouTube Music desktop player with lossless audio, lyrics, and spectrum inspector"
arch=('x86_64')
url="https://github.com/efzynx/BitChord-Desktop"
license=('GPL-3.0-or-later')
depends=(
    'alsa-lib'
    'freetype2'
    'gtk3'
    'hicolor-icon-theme'
    'libglvnd'
    'libx11'
    'libxext'
    'libxi'
    'libxrender'
    'libxtst'
    'xdg-utils'
    'zlib'
)
provides=('bitchord')
conflicts=('bitchord')
options=('!strip')
source_x86_64=(
    "BitChord-1.10.2-beta.1-linux-x64.tar.gz::https://github.com/efzynx/BitChord-Desktop/releases/download/v1.10.2-beta.1/BitChord-1.10.2-beta.1-linux-x64.tar.gz"
    "bitchord.desktop"
    "bitchord.png"
)
sha256sums_x86_64=(
    '0bf34a95e2d99e36594ce1f9beb83396dc362294dbc89483dd9769a1742fe15d'
    '49260a7602c56d6eed99819fcc69409b66c7cd30065bab552659c1fe89ba9fb6'
    '9b158be1d5a6f9350a922e8fe7a1ddccf870f36605897160cf51b3d184f1c4cf'
)

package() {
    install -dm755 "${pkgdir}/opt/bitchord"
    cp -a "${srcdir}/BitChord/." "${pkgdir}/opt/bitchord/"

    chmod 755 "${pkgdir}/opt/bitchord/bin/BitChord"
    if [ -f "${pkgdir}/opt/bitchord/bin/party-server" ]; then
        chmod 755 "${pkgdir}/opt/bitchord/bin/party-server"
    fi
    find "${pkgdir}/opt/bitchord" -type f -name "*.so*" -exec chmod 755 {} +
    if [ -d "${pkgdir}/opt/bitchord/lib/runtime" ]; then
        find "${pkgdir}/opt/bitchord/lib/runtime" -type f \( -path "*/bin/*" -o -name "jspawnhelper" -o -name "*.so*" \) -exec chmod 755 {} +
    fi

    install -dm755 "${pkgdir}/usr/bin"
    ln -s /opt/bitchord/bin/BitChord "${pkgdir}/usr/bin/bitchord"

    install -Dm644 "${srcdir}/bitchord.desktop" "${pkgdir}/usr/share/applications/bitchord.desktop"
    install -Dm644 "${srcdir}/bitchord.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/bitchord.png"
}
