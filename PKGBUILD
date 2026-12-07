# Maintainer: Guru <anjanaya@gmail.com>
pkgname=scarlet-bin
pkgver=0.1.1220
pkgrel=1
pkgdesc="Single-user AI video editor"
arch=('x86_64')
url="https://github.com/Forward-Future/scarlet"
license=('MIT')
depends=('ffmpeg' 'gst-plugins-base' 'gst-plugins-good' 'gst-plugins-bad' 'gst-libav'
         'bubblewrap' 'socat' 'nss' 'nspr' 'mesa' 'alsa-lib' 'at-spi2-core' 'dbus'
         'expat' 'systemd-libs' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext'
         'libxfixes' 'libxkbcommon' 'libxrandr' 'ttf-liberation' 'webkit2gtk-4.1' 'gtk3'
         'hicolor-icon-theme')
provides=('scarlet')
conflicts=('scarlet')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.deb::https://github.com/Forward-Future/scarlet/releases/download/v${pkgver}/Scarlet-${pkgver}-Ubuntu-24.04-amd64.deb"
        "LICENSE-${pkgver}::https://raw.githubusercontent.com/Forward-Future/scarlet/v${pkgver}/LICENSE")
noextract=("LICENSE-${pkgver}")
sha256sums=('39bb9bd94a37a5baa745936db696bfe53d12b94abf4ea90b09f3685126b70365'
            'f07a1d8fd5bb4f367946fa36001450b5844fa5290ed89830c292042d98035446')

package() {
    bsdtar -xf "${srcdir}/data.tar.gz" -C "${pkgdir}"
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
