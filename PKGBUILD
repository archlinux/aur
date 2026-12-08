# Maintainer: wergosam
pkgname=kifix
pkgver=1.1.2
pkgrel=1
pkgdesc='KI-Shell-Assistent für Linux (PyQt6; Ollama, Anthropic oder OpenAI-kompatibel)'
arch=('any')
url='https://github.com/wergosam/kifix'
license=('GPL-3.0-or-later')
depends=('python' 'python-pyqt6')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
optdepends=('python-keyring: API-Keys im Passwortspeicher (KDE Wallet) statt in config.json'
            'polkit: grafische Passwortabfrage beim Installieren fehlender Programme'
            'ksshaskpass: grafische sudo-Passwortabfrage unter KDE'
            'ollama: systemweite lokale KI (sonst richtet kifix eine eigene im Home-Verzeichnis ein)')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('ebca9a27d85d9002cf14e122fd8ad085c59da13d8bdbb71603bc7b66a0454094')

build() {
    cd "$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

check() {
    cd "$pkgname-$pkgver"
    QT_QPA_PLATFORM=offscreen python -m pytest -q
}

package() {
    cd "$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 data/kifix.desktop "$pkgdir/usr/share/applications/kifix.desktop"
    install -Dm644 data/kifix.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/kifix.svg"
}
