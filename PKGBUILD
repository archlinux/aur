# Maintainer: Nomadcxx <https://github.com/Nomadcxx/NZBduck>
pkgname=nzbduck
pkgver=1.1.0
pkgrel=1
pkgdesc='Linux-first Usenet downloader with strict disk accounting and SABnzbd API compatibility'
arch=('x86_64' 'aarch64')
url='https://github.com/Nomadcxx/NZBduck'
license=('GPL-3.0-or-later')
depends=('bubblewrap' 'util-linux' 'coreutils' 'unrar' '7zip' 'par2cmdline')
optdepends=('par2cmdline-turbo: faster SIMD PAR2 verification and repair')
makedepends=('go>=1.26' 'nodejs' 'npm' 'gcc')
options=('!lto' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7f73e7cc3166383a00853a3468289a3a67e3e079cbcf6a693dd33248f36f10ed')

build() {
  cd "${srcdir}/NZBduck-${pkgver}"
  (cd web && npm ci && npm run build)
  export CGO_ENABLED=1
  go build -p 2 \
    -trimpath \
    -tags 'netgo osusergo' \
    -ldflags '-s -w -linkmode external -extldflags -static' \
    -o nzbduck .
}

package() {
  cd "${srcdir}/NZBduck-${pkgver}"
  install -Dm755 nzbduck "${pkgdir}/usr/bin/nzbduck"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 packaging/systemd/nzbduck.service "${pkgdir}/usr/lib/systemd/system/nzbduck.service"
  install -Dm644 packaging/systemd/nzbduck.sysusers "${pkgdir}/usr/lib/sysusers.d/nzbduck.conf"
  install -Dm644 packaging/systemd/nzbduck.tmpfiles "${pkgdir}/usr/lib/tmpfiles.d/nzbduck.conf"
  install -Dm644 packaging/systemd/override.conf.example "${pkgdir}/usr/share/doc/${pkgname}/override.conf.example"
}
