# Maintainer: TheGuit <theguit@theguit.net>
# Published by TheGuit/arkeep-aur until arkeep-io/arkeep#334 lets GoReleaser publish it.
pkgname='arkeep-agent-bin'
pkgver=0.14.1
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
sha256sums_aarch64=('b55ca12e749f7e9b2ab7241ca5dcae96e2b7895478729cf1b0c03b2e0e3b0cbb')
sha256sums_armv7h=('6092fa6d39c407ee09482a1180f7686f34c9d48f4b4ca617de58d32b2d99308d')
sha256sums_x86_64=('9125ad2d1588e288061828d36da1f34868573c799ff76f0f1687a5741c7fd3ce')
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
