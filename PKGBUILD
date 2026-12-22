# Maintainer: Carmine Paolino <carmine@paolino.me>
pkgname=takt-bin
pkgver=0.4.0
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
source_x86_64=("https://github.com/crmne/takt/releases/download/v0.4.0/takt_0.4.0_linux_amd64.tar.gz")
source_aarch64=("https://github.com/crmne/takt/releases/download/v0.4.0/takt_0.4.0_linux_arm64.tar.gz")
sha256sums_x86_64=('88c515aeedc5ec7eac12d58f36ee7662509f442b2c98c292c70eb7f740111554')
sha256sums_aarch64=('da0ffc675760b6ef4be60ee2e0ba425997ab92510f0fad9c94a3c90c88860f3f')

package() {
  cd "${srcdir}"

  install -Dm755 "takt" "${pkgdir}/usr/bin/takt"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "packaging/systemd/takt.service" "${pkgdir}/usr/lib/systemd/user/takt.service"
  install -Dm644 "packaging/systemd/takt-jobs.slice" "${pkgdir}/usr/lib/systemd/user/takt-jobs.slice"
}
