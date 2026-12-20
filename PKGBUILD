# Maintainer: delta-whiplash <delta@delta-net.ovh>

pkgname=bitchord-bin
_appname=BitChord
pkgver=1.11.0
pkgrel=1
_tag=v1.11
pkgdesc="A modern YouTube Music client with clean aesthetics inspired by Apple Music (prebuilt)"
arch=('x86_64')
url="https://github.com/TeamBitChord/BitChord-PC"
license=('GPL-3.0-only')
depends=('alsa-lib' 'at-spi2-core' 'gtk3' 'libnotify' 'libsecret' 'libxss'
         'libxtst' 'nss' 'util-linux-libs' 'xdg-utils')
makedepends=('imagemagick')
optdepends=('libappindicator-gtk3: system tray icon')
provides=('bitchord')
conflicts=('bitchord')
options=('!strip')

source=(
    "${_appname}-${pkgver}-linux-amd64.deb::https://github.com/TeamBitChord/BitChord-PC/releases/download/${_tag}/${_appname}-${pkgver}-linux-amd64.deb"
    "LICENSE-${pkgver}::https://raw.githubusercontent.com/TeamBitChord/BitChord-PC/main/LICENSE"
)
sha256sums=('90b634c8bbc38a9be47a5295ed9ecac1de85bb6221b1e8395164fd5dd400f27a'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')

# The deb is an Electron bundle installed under /opt/BitChord,
# with a .desktop entry and a hicolor icon.
prepare() {
    bsdtar -xf "${_appname}-${pkgver}-linux-amd64.deb" -C "${srcdir}"
    bsdtar -xf "${srcdir}/data.tar.xz" -C "${srcdir}"
}

package() {
    # ---- Application tree ---------------------------------------
    install -dm755 "${pkgdir}/opt"
    cp -a "${srcdir}/opt/BitChord" "${pkgdir}/opt/BitChord"

    # ---- Launcher in PATH ----------------------------------------
    install -dm755 "${pkgdir}/usr/bin"
    ln -s /opt/BitChord/bitchord "${pkgdir}/usr/bin/bitchord"

    # ---- .desktop file ------------------------------------------
    install -Dm644 "${srcdir}/usr/share/applications/bitchord.desktop" \
        "${pkgdir}/usr/share/applications/bitchord.desktop"
    sed -i 's|^Exec=/opt/BitChord/bitchord|Exec=/usr/bin/bitchord|' \
        "${pkgdir}/usr/share/applications/bitchord.desktop"

    # ---- Icon ---------------------------------------------------
    # Ship every standard hicolor size: some icon resolvers ignore
    # non-standard directories like 1024x1024 (observed as a placeholder
    # icon in launchers and tray menus).
    _icon="${srcdir}/usr/share/icons/hicolor/1024x1024/apps/bitchord.png"
    install -Dm644 "$_icon" \
        "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/bitchord.png"
    for _s in 16 24 32 48 64 128 256 512; do
        install -dm755 "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps"
        magick "$_icon" -resize "${_s}x${_s}" \
            "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps/bitchord.png"
        chmod 644 "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps/bitchord.png"
    done

    # ---- License ------------------------------------------------
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
