# Maintainer: Joël Müller <mail@joelmueller.ch>

pkgname=dopeiptv-git
pkgver=2.1.1.r6.g7f861e9
pkgrel=1
pkgdesc='Linux IPTV player with Xtream Codes, M3U, EPG, timeshift, recording and multiview (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/slimture/dopeIPTV'
license=('GPL-3.0-or-later')
depends=(
    'python'
    'python-pyqt6'
    'python-requests'
    'python-cryptography'
    'qt6-svg'
    'openssl'
    'alsa-lib'
    'hicolor-icon-theme'
)
makedepends=(
    'git'
    'rust'
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
optdepends=(
    'libpulse: the sound outputs by name, and sound sent untouched to an amplifier'
    'libva: hardware decoding with VA-API'
    'vulkan-icd-loader: hardware decoding with Vulkan'
    'qt6-imageformats: posters and logos in WebP'
    'yt-dlp: YouTube, Twitch and similar sites'
    'python-pysdl2: game controllers in TV mode'
)

provides=('dopeiptv')
conflicts=(
    'dopeiptv'
)

source=(
    'dopeIPTV::git+https://github.com/slimture/dopeIPTV.git'
)
i
sha256sums=('SKIP')

pkgver() {
    cd "${srcdir}/dopeIPTV"

    git describe \
        --long \
        --tags \
        --abbrev=7 \
        | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cd "${srcdir}/dopeIPTV"

    python -m build \
        --wheel \
        --no-isolation
}

package() {
    cd "${srcdir}/dopeIPTV"

    python -m installer \
        --destdir="${pkgdir}" \
        dist/*.whl

    install -Dm644 dopeiptv.desktop \
        "${pkgdir}/usr/share/applications/dopeiptv.desktop"

    install -Dm644 LICENSE \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
