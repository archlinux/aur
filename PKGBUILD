# Maintainer: Fofo Rivera <foforivera@gmail.com>
pkgname=pocketcli
pkgver=1.13.3
pkgrel=2
pkgdesc="Terminal UI client for Pocket Casts - browse podcasts, sync playback, manage subscriptions"
arch=('any')
url="https://github.com/foforivera/pocketcli"
license=('MIT')
depends=('python' 'python-httpx' 'mpv')
optdepends=('mpv-mpris: media keys and desktop media widgets')
# The version is in the file name, so a download left in the cache is never reused
source=("pocketcli-${pkgver}.py::https://raw.githubusercontent.com/foforivera/pocketcli/v${pkgver}/pocketcli.py")
sha256sums=('89c3e2c35c59c7fbea4de23b37e2fc7eda0131eba4a80d4bd4bdc287820d9c65')

package() {
    install -Dm755 "${srcdir}/pocketcli-${pkgver}.py" "${pkgdir}/usr/bin/pocketcli"
    install -Dm644 /dev/stdin "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE" << 'LICENSE'
MIT License - Copyright (c) 2026 Fofo Rivera
LICENSE
}
