# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=vyank
pkgver=0.4.0
pkgrel=1
pkgdesc="Tkinter YouTube downloader for videos, audio, playlists, and channels."
arch=('any')
url="https://pypi.org/project/vyank/"
license=('MIT')
depends=('python' 'tk' 'python-pytubefix' 'yt-dlp' 'ffmpeg')
optdepends=('zenity: native file and folder dialogs')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('9a33778730241acab7f4b31c74fa5819ca9a3f178780d338f1386280410d71ab')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
