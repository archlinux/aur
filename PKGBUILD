# Maintainer: Karlach-xd <zarieltiefling@protonmail.com>

pkgname=ante-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Ante — A self-contained coding agent."
arch=('x86_64' 'aarch64')
url="https://ante.run"
license=('LicenseRef-ante-binary-preview')
depends=()
provides=('ante')
conflicts=('ante')
options=('!strip')

_baseurl="https://download.ante.run/releases/v${pkgver}"

source=("BINARY-TERMS.md")
source_x86_64=("ante-v${pkgver}-linux-x86_64-musl.tar.gz::${_baseurl}/ante-v${pkgver}-linux-x86_64-musl.tar.gz")
source_aarch64=("ante-v${pkgver}-linux-arm64-musl.tar.gz::${_baseurl}/ante-v${pkgver}-linux-arm64-musl.tar.gz")

sha256sums=('8704fc36dc5f6f29d1764aa26058c70452f9d75687bb815b0efe7cb01ce46dac')
sha256sums_x86_64=('04c78f6ca2e5f043dcc70dc07cd7e09ae89845dd5b55847f711dffe2c19f3ceb')
sha256sums_aarch64=('b99ebae501222d5168e33e9f6263dcc3a5147aa74c950bd492a658bebce59419')

package() {
    install -Dm755 "$srcdir/ante" "$pkgdir/usr/bin/ante"
    install -Dm644 "$srcdir/BINARY-TERMS.md" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

