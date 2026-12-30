# Maintainer: Project maintainers
pkgname=colophon-bin
pkgver=0.0.55
pkgrel=1
pkgdesc='Markdown static site generator with themes and pluggable publishers'
url=https://github.com/jmylchreest/colophon
arch=(x86_64 aarch64)
license=(Apache-2.0)
provides=(colophon)
conflicts=(colophon)

source_x86_64=(colophon-bin-0.0.55-x86_64-colophon_0.0.55_linux_amd64.tar.gz::https://github.com/jmylchreest/colophon/releases/download/v0.0.55/colophon_0.0.55_linux_amd64.tar.gz)
sha256sums_x86_64=(f01e340b4eaecbd7935505645ce653732e654aa661175b799020013e37c20392)

source_aarch64=(colophon-bin-0.0.55-aarch64-colophon_0.0.55_linux_arm64.tar.gz::https://github.com/jmylchreest/colophon/releases/download/v0.0.55/colophon_0.0.55_linux_arm64.tar.gz)
sha256sums_aarch64=(a34e9de9a571d1bf937eaf55a41bcbf543f844b8822f5b1c43d1805818ff6b40)

source=(colophon-bin-0.0.55-extra0::https://raw.githubusercontent.com/jmylchreest/colophon/v0.0.55/LICENSE)
sha256sums=(25066970ea0a1dc0f4a791b97ed2e5025450031637d0e9621c03d1bb3048929c)

package() {
  install -Dm644 "$srcdir/colophon-bin-0.0.55-extra0" "$pkgdir/usr/share/licenses/colophon-bin/LICENSE"
  install -Dm755 "$srcdir/colophon" "$pkgdir/usr/bin/colophon"
}
