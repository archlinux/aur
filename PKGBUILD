# Maintainer: Project maintainers
pkgname=colophon-bin
pkgver=0.0.54
pkgrel=1
pkgdesc='Markdown static site generator with themes and pluggable publishers'
url=https://github.com/jmylchreest/colophon
arch=(x86_64 aarch64)
license=(Apache-2.0)
provides=(colophon)
conflicts=(colophon)

source_x86_64=(colophon-bin-0.0.54-x86_64-colophon_0.0.54_linux_amd64.tar.gz::https://github.com/jmylchreest/colophon/releases/download/v0.0.54/colophon_0.0.54_linux_amd64.tar.gz)
sha256sums_x86_64=(48e51cd58261276d63a1037c9badda0d28e33462c9340948f5c853509395c409)

source_aarch64=(colophon-bin-0.0.54-aarch64-colophon_0.0.54_linux_arm64.tar.gz::https://github.com/jmylchreest/colophon/releases/download/v0.0.54/colophon_0.0.54_linux_arm64.tar.gz)
sha256sums_aarch64=(3691b642aa19ba5faebb062d78974862301b9a6ead76f49568fb852b48e1d2b3)

source=(colophon-bin-0.0.54-extra0::https://raw.githubusercontent.com/jmylchreest/colophon/v0.0.54/LICENSE)
sha256sums=(25066970ea0a1dc0f4a791b97ed2e5025450031637d0e9621c03d1bb3048929c)

package() {
  install -Dm644 "$srcdir/colophon-bin-0.0.54-extra0" "$pkgdir/usr/share/licenses/colophon-bin/LICENSE"
  install -Dm755 "$srcdir/colophon" "$pkgdir/usr/bin/colophon"
}
