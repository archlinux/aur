# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=vyank
pkgver=0.3.0
pkgrel=1
pkgdesc="Tkinter YouTube downloader for videos, audio, playlists, and channels."
arch=('any')
url="https://pypi.org/project/vyank/"
license=('MIT')
depends=('python' 'tk' 'python-pytubefix' 'yt-dlp' 'ffmpeg')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('0dfbf017c9f89b7ebed48d29265534b5c4918ba2371db249c26ec2d80213c41c')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
