# Maintainer: Carmine Paolino <carmine@paolino.me>
pkgname=takt-bin
pkgver=0.4.3
pkgrel=1
pkgdesc="The agent-native job scheduler for your software factory"
arch=('x86_64' 'aarch64')
url="https://takt.now"
license=('AGPL-3.0-only')
depends=('docker' 'docker-buildx' 'git' 'bubblewrap')
optdepends=('systemd: user service and cgroup v2 resource limits for worker jobs')
provides=('takt')
conflicts=('takt' 'takt-git')
options=('!debug' '!strip')
source_x86_64=("https://github.com/crmne/takt/releases/download/v0.4.3/takt_0.4.3_linux_amd64.tar.gz")
source_aarch64=("https://github.com/crmne/takt/releases/download/v0.4.3/takt_0.4.3_linux_arm64.tar.gz")
sha256sums_x86_64=('4f6fd665ac2f3bf399b3e3d3e79a4dd264b12b578dbb6eaef5ced6488bcc4c27')
sha256sums_aarch64=('0a4b69ec531ffb626e727a08cb4147ce579029b0cd284d5e39ab44895be94225')

package() {
  cd "${srcdir}"

  install -Dm755 "takt" "${pkgdir}/usr/bin/takt"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "packaging/systemd/takt.service" "${pkgdir}/usr/lib/systemd/user/takt.service"
  install -Dm644 "packaging/systemd/takt-jobs.slice" "${pkgdir}/usr/lib/systemd/user/takt-jobs.slice"
}
