# Maintainer: Popolon <popolon @ popolon.org >

pkgname='videomass'
pkgver='6.1.40'
pkgrel=1
pkgdesc="A cross-platform GUI for FFmpeg and youtube-dl or yt-dlp"
url="http://jeanslack.github.io/Videomass/"
depends=('python' 'python-wxpython' 'python-pypubsub' 'python-requests' 'python-hatchling' 'ffmpeg')
optdepends=(
'atomicparsley: For parsing MP4 metadata'
'yt-dlp: Modernified version of youtube-dl, for extracting videos'
)
makedepends=('python-setuptools' 'python-build' 'python-installer' 'python-wheel' 'python-babel')
license=('GPL-3.0-only')
arch=('any')
source=("https://github.com/jeanslack/${pkgname^}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7fa365dbd5b961ad1e8f7d2b67c655ae631f30f101234c85f121e17a9c162027')

build() {
    cd "${srcdir}/${pkgname^}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    depends+=()
    cd "${srcdir}/${pkgname^}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
}
