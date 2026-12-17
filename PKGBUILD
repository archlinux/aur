# Maintainer: fr0stb1rd <fr0stb1rd@proton.me>

pkgname=jubbio-bin
_pkgname=jubbio
pkgver=4.2.8
pkgrel=1
pkgdesc="Desktop client for the Jubbio community chat and voice platform"
arch=('x86_64')
url="https://jubbio.com"
_repo="https://github.com/jubbio/jubbio"
license=('AGPL-3.0-only')
depends=(
    'alsa-lib'
    'cairo'
    'dbus'
    'gcc-libs'
    'glib2'
    'glibc'
    'gtk3'
    'hicolor-icon-theme'
    'libdrm'
    'libglvnd'
    'libsoup3'
    'libx11'
    'libxcb'
    'libxcomposite'
    'libxdamage'
    'libxext'
    'libxfixes'
    'libxkbcommon'
    'libxkbcommon-x11'
    'libxrandr'
    'libxtst'
    'mesa'
    'wayland'
    'webkit2gtk-4.1'
)
optdepends=(
    'gnome-keyring: secure storage for saved sign-ins (any Secret Service provider works)'
    'libpulse: PulseAudio audio backend'
    'libva: hardware accelerated video encoding and decoding (VA-API)'
    'nvidia-utils: NVENC/NVDEC hardware video codecs on NVIDIA GPUs'
    'pipewire: screen sharing and camera capture through PipeWire'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')

# Upstream builds every release in GitHub Actions and publishes the signed
# Jubbio.deb on its GitHub release. The asset name carries no version, so the
# local file name does. A deb install cannot replace itself (only the AppImage
# can), so pacman stays in charge of updates.
source_x86_64=("${pkgname}-${pkgver}.deb::${_repo}/releases/download/v${pkgver}/Jubbio.deb")
sha512sums_x86_64=('e894f81f5c4bb8b1fa84a6e584fe077a0b8717959b3c2e425bc0669c794a8c4e9bd92452f448d41b73dd419189b38b8b96d82c24e4d6a50f9011ea8c12b4e911')

package() {
    # makepkg unpacks the outer .deb; the payload compression may change between releases
    bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}"

    # Upstream ships /usr/bin/Jubbio (its desktop file uses Exec=Jubbio); add a lowercase alias
    test -x "${pkgdir}/usr/bin/Jubbio"
    ln -s Jubbio "${pkgdir}/usr/bin/${_pkgname}"

    # The code is AGPL-3.0 (covered by the licenses package); the third-party notices are not
    install -Dm644 "${pkgdir}/usr/share/doc/${_pkgname}/THIRD_PARTY_NOTICES.md" \
        "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
}
