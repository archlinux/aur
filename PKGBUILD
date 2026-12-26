# Maintainer: Carmine Paolino <carmine@paolino.me>
pkgname=takt-bin
pkgver=0.4.1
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
source_x86_64=("https://github.com/crmne/takt/releases/download/v0.4.1/takt_0.4.1_linux_amd64.tar.gz")
source_aarch64=("https://github.com/crmne/takt/releases/download/v0.4.1/takt_0.4.1_linux_arm64.tar.gz")
sha256sums_x86_64=('a49afa18e1c93d2f974e93cc4aac69129e84e49479974ac4e92182b5132f26de')
sha256sums_aarch64=('1d2478854f1d9dd1d20e4c13b1cd2c8205d792515d171a15bd59bdbb7e926af7')

package() {
  cd "${srcdir}"

  install -Dm755 "takt" "${pkgdir}/usr/bin/takt"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "packaging/systemd/takt.service" "${pkgdir}/usr/lib/systemd/user/takt.service"
  install -Dm644 "packaging/systemd/takt-jobs.slice" "${pkgdir}/usr/lib/systemd/user/takt-jobs.slice"
}
