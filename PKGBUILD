# Maintainer: Project maintainers
pkgname=colophon-bin
pkgver=0.0.56
pkgrel=1
pkgdesc='Markdown static site generator with themes and pluggable publishers'
url=https://github.com/jmylchreest/colophon
arch=(x86_64 aarch64)
license=(Apache-2.0)
provides=(colophon)
conflicts=(colophon)

source_x86_64=(colophon-bin-0.0.56-x86_64-colophon_0.0.56_linux_amd64.tar.gz::https://github.com/jmylchreest/colophon/releases/download/v0.0.56/colophon_0.0.56_linux_amd64.tar.gz)
sha256sums_x86_64=(b04569b189a186cd1d780d3bd37e3da6d2687190a26dbbf5e4ce626a43c12778)

source_aarch64=(colophon-bin-0.0.56-aarch64-colophon_0.0.56_linux_arm64.tar.gz::https://github.com/jmylchreest/colophon/releases/download/v0.0.56/colophon_0.0.56_linux_arm64.tar.gz)
sha256sums_aarch64=(9de511a88cf9ce74f23a1b764cbcea9c6fb71fd5508ccdefd9dcc2fc4f1aeec9)

source=(colophon-bin-0.0.56-extra0::https://raw.githubusercontent.com/jmylchreest/colophon/v0.0.56/LICENSE)
sha256sums=(25066970ea0a1dc0f4a791b97ed2e5025450031637d0e9621c03d1bb3048929c)

package() {
  install -Dm644 "$srcdir/colophon-bin-0.0.56-extra0" "$pkgdir/usr/share/licenses/colophon-bin/LICENSE"
  install -Dm755 "$srcdir/colophon" "$pkgdir/usr/bin/colophon"
}
