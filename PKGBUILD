# Maintainer: TheGuit <theguit@theguit.net>
# Published by TheGuit/arkeep-aur until arkeep-io/arkeep#334 lets GoReleaser publish it.
pkgname='arkeep-agent-bin'
pkgver=0.14.0
pkgrel=1
pkgdesc='Arkeep backup agent (restic-based), prebuilt binary'
url='https://github.com/arkeep-io/arkeep'
arch=('aarch64' 'armv7h' 'x86_64')
license=('Apache-2.0')
provides=('arkeep-agent')
# arkeep-bin, an earlier AUR package of the agent, installs
# the same /usr/bin/arkeep-agent.
conflicts=('arkeep-agent' 'arkeep-bin')
optdepends=('docker: automatic container and volume discovery')
backup=('etc/arkeep/agent.env')
install=arkeep-agent.install
# Keep the released binary as built and attested upstream.
options=('!strip' '!debug')

_release="https://github.com/arkeep-io/arkeep/releases/download/v${pkgver}"
source_aarch64=("${pkgname}_${pkgver}_aarch64.tar.gz::${_release}/arkeep-agent_linux_arm64.tar.gz")
sha256sums_aarch64=('371a00de9108f06e51c0dde43ea487da0868bd49af632b35b233b86fea02f6b1')
sha256sums_armv7h=('6b4ef63a58971db4d32f51803913ee4cbed91360426b3efd6aafe45f2e2add11')
sha256sums_x86_64=('379f02927eff7f6f322a9a78ba5ae35901811dd57ace2bda2d5c4286ec0681f8')
source_armv7h=("${pkgname}_${pkgver}_armv7h.tar.gz::${_release}/arkeep-agent_linux_arm.tar.gz")
source_x86_64=("${pkgname}_${pkgver}_x86_64.tar.gz::${_release}/arkeep-agent_linux_amd64.tar.gz")

package() {
  install -Dm755 ./arkeep-agent "${pkgdir}/usr/bin/arkeep-agent"
  install -Dm644 ./LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  # The upstream unit targets /usr/local/bin.
  sed 's#/usr/local/bin/arkeep-agent#/usr/bin/arkeep-agent#' ./deploy/systemd/arkeep-agent.service \
    | install -Dm644 /dev/stdin "${pkgdir}/usr/lib/systemd/system/arkeep-agent.service"

  # Holds the agent secret: readable by root only, like the agent itself.
  # The enrollment address is derived from ARKEEP_SERVER_ADDR unless set.
  printf '%s\n' 'ARKEEP_SERVER_ADDR=localhost:9090' 'ARKEEP_AGENT_SECRET=' '#ARKEEP_SERVER_HTTP_ADDR=https://arkeep.example.com' \
    | install -Dm600 /dev/stdin "${pkgdir}/etc/arkeep/agent.env"
}
