# Maintainer: badlinuxuser <your-email@example.com>  # <- put your real name and e-mail here
pkgname=tgmedia
pkgver=1.0.0
pkgrel=1
pkgdesc='TUI/CLI downloader of media (video, photos, music) from Telegram channels'
arch=('any')
url='https://github.com/badlinuxuser/tgmedia'
license=('MIT')
depends=('python' 'python-telethon' 'python-rich')
makedepends=('python-build' 'python-installer' 'python-poetry-core')
optdepends=('python-cryptg: faster encryption, noticeably speeds up downloads'
            'python-python-socks: proxy support (socks4, socks5, http)')
source=("$pkgname-$pkgver.tar.gz::https://files.pythonhosted.org/packages/source/${pkgname::1}/$pkgname/$pkgname-$pkgver.tar.gz")
sha256sums=('f2f58337af9de6d7ef4d344586cc7cfb71dd7764b289d415f50a17f0158e34e3')

build() {
    cd "$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
