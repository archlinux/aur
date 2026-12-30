# Maintainer: Jonas Leder <info@jonasled.de>
pkgname=tscircuit-desktop-bin
pkgver=0.1.85
pkgrel=1
pkgdesc="Desktop app for designing electronics with tscircuit and AI, with chat alongside a live Circuit JSON preview"
arch=('x86_64')
url="https://github.com/tscircuit/tscircuit-desktop"
license=('MIT')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'gcc-libs' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme'
         'libcups' 'libnotify' 'libsecret' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes'
         'libxkbcommon' 'libxrandr' 'libxss' 'libxtst' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs' 'xdg-utils')
optdepends=('vulkan-icd-loader: GPU accelerated speech transcription')
provides=('tscircuit-desktop')
conflicts=('tscircuit-desktop')
options=(!strip)
_debfile="tscircuit-desktop-${pkgver}-amd64.deb"
source=("${url}/releases/download/v${pkgver}/${_debfile}")
noextract=("${_debfile}")
sha256sums=('19ae1bff5d5ae36096622388362c38a78eff3edf00cb417d75235b01e169c7ff')

package() {
    bsdtar -xOf "${_debfile}" 'data.tar.*' | bsdtar -xf - -C "${pkgdir}"

    local appdir="${pkgdir}/opt/tscircuit desktop"
    # the app disables its self-updater (which installs .deb files) when no update feed is configured
    rm "${appdir}/resources/app-update.yml"
    # needed on kernels without unprivileged user namespaces
    chmod 4755 "${appdir}/chrome-sandbox"

    install -d "${pkgdir}/usr/bin"
    ln -s "/opt/tscircuit desktop/tscircuit-desktop-app" "${pkgdir}/usr/bin/tscircuit-desktop-app"
    install -Dm644 "${pkgdir}/usr/share/doc/tscircuit-desktop/copyright" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
