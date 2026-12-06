# Maintainer: Carmine Paolino <carmine@paolino.me>
pkgname=takt-bin
pkgver=0.1.2
pkgrel=1
pkgdesc="The agent-native job scheduler for your software factory"
arch=('x86_64' 'aarch64')
url="https://takt.now"
license=('AGPL-3.0-only')
depends=('docker' 'docker-buildx' 'git')
optdepends=('systemd: user service and cgroup v2 resource limits for worker jobs')
provides=('takt')
conflicts=('takt' 'takt-git')
options=('!debug' '!strip')
source_x86_64=("https://github.com/crmne/takt/releases/download/v0.1.2/takt_0.1.2_linux_amd64.tar.gz")
source_aarch64=("https://github.com/crmne/takt/releases/download/v0.1.2/takt_0.1.2_linux_arm64.tar.gz")
sha256sums_x86_64=('d97b15527002f89ee3a03a8fbe21c5f528bbf38a2c901986460c01352b81b993')
sha256sums_aarch64=('3634df10b84f3042c0e90e30997ba7ef169bee74a16f825c1db589285bfa6a1a')

package() {
  cd "${srcdir}"

  install -Dm755 "takt" "${pkgdir}/usr/bin/takt"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "packaging/systemd/takt.service" "${pkgdir}/usr/lib/systemd/user/takt.service"
  install -Dm644 "packaging/systemd/takt-jobs.slice" "${pkgdir}/usr/lib/systemd/user/takt-jobs.slice"
}
