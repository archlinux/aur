# Maintainer: Carmine Paolino <carmine@paolino.me>
pkgname=takt-bin
pkgver=0.2.0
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
source_x86_64=("https://github.com/crmne/takt/releases/download/v0.2.0/takt_0.2.0_linux_amd64.tar.gz")
source_aarch64=("https://github.com/crmne/takt/releases/download/v0.2.0/takt_0.2.0_linux_arm64.tar.gz")
sha256sums_x86_64=('ffc6b423273805e8f5ddcc9c4807befd024b83f09ab04a96d9772a970e3c86dd')
sha256sums_aarch64=('8368a3002cab5af930901bd652ff66c673625ed09f74a5145bc158407f73c51b')

package() {
  cd "${srcdir}"

  install -Dm755 "takt" "${pkgdir}/usr/bin/takt"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "packaging/systemd/takt.service" "${pkgdir}/usr/lib/systemd/user/takt.service"
  install -Dm644 "packaging/systemd/takt-jobs.slice" "${pkgdir}/usr/lib/systemd/user/takt-jobs.slice"
}
