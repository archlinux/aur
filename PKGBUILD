# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=access-log-exporter-bin
pkgver=1.0.8
pkgrel=1
pkgdesc="Prometheus exporter that turns nginx syslog access logs into metrics"
arch=('x86_64' 'aarch64')
url="https://github.com/jkroepke/access-log-exporter"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/access-log-exporter_${pkgver}_linux_amd64.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/access-log-exporter_${pkgver}_linux_arm64.tar.xz")
sha256sums_x86_64=('002c686494cae978fffd515a8bea86f2492be26b569e16a19f51c4a2bc88999d')
sha256sums_aarch64=('22eb32dd98e5aaf1dfeb6d4a8f22506734e127a526b48e7f47de1c7847032f19')

package() {
  install -Dm755 "access-log-exporter" "${pkgdir}/usr/bin/access-log-exporter"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  # Keep the directory tree: most third-party files are all called LICENSE.
  find 3rdpartylicenses -type f -exec install -Dm644 {} "${pkgdir}/usr/share/licenses/${pkgname}/{}" \;
}
