# Maintainer: jaoppb <https://github.com/jaoppb>
# Installs the static musl binaries of an Aegis release. `just arch-update <version>` bumps pkgver and the checksums.
pkgbase=aegis-bin
pkgname=(aegis-bin aegis-agent-bin aegis-controller-bin)
pkgver=0.5.0
pkgrel=1
pkgdesc='GitOps for Docker Compose stacks: the CLI, the host agent and the controller (release binaries)'
arch=(x86_64 aarch64)
url='https://github.com/jaoppb/aegis'
license=(Apache-2.0)
options=(!strip !debug)
# The units, env examples and LICENSE come from the tagged source tree, the binaries from the release archive.
source=("aegis-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
source_x86_64=("aegis-v$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/aegis-v$pkgver-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("aegis-v$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/aegis-v$pkgver-aarch64-unknown-linux-musl.tar.gz")
sha256sums=('950f7563831e86822109de5564c35822ccb5a9c07c380721bf7b58b76349c8b5')
sha256sums_x86_64=('b82c185114170701d3e8eab5d9fea4b4ed7364a8bcee93be500b87aab479b26a')
sha256sums_aarch64=('a8061f6eb5d2330a704189efa1be97395f9c35ea29a79086f61bc67e66f172ec')

package_aegis-bin() {
  pkgdesc='Command line to validate, diff, sync and install GitOps stacks'
  provides=(aegis)
  conflicts=(aegis)
  optdepends=('docker: aegis install installs the agent and controller as containers')
  cd "aegis-v$pkgver-$CARCH-unknown-linux-musl"
  install -Dm755 aegis -t "$pkgdir/usr/bin"
  cp -r share "$pkgdir/usr/share"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_aegis-agent-bin() {
  pkgdesc='Host agent that converges Docker Compose stacks to the repository'
  provides=(aegis-agent)
  conflicts=(aegis-agent)
  depends=(git docker docker-compose tailscale)
  install -Dm755 "aegis-v$pkgver-$CARCH-unknown-linux-musl/aegis-agent" -t "$pkgdir/usr/bin"
  cd "aegis-$pkgver"
  install -Dm644 contrib/systemd/aegis-agent.service contrib/systemd/aegis-agent-native.service \
    -t "$pkgdir/usr/lib/systemd/system"
  install -Dm644 contrib/systemd/agent.env.example -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  # The native unit runs as the user aegis, which needs the docker group to drive Compose and is the Tailscale operator (`tailscale set --operator=aegis`, for the TLS certificate).
  printf 'u aegis - "Aegis agent" /var/lib/aegis\nm aegis docker\n' |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/sysusers.d/aegis-agent.conf"
  printf 'd /etc/aegis 0755 root root -\nd /etc/aegis/credentials 0700 root root -\nd /var/lib/aegis 0750 :aegis :aegis -\n' |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/tmpfiles.d/aegis-agent.conf"
}

package_aegis-controller-bin() {
  pkgdesc='Controller that fetches the repository and tells the agents what to run'
  provides=(aegis-controller)
  conflicts=(aegis-controller)
  depends=(git tailscale)
  install -Dm755 "aegis-v$pkgver-$CARCH-unknown-linux-musl/aegis-controller" -t "$pkgdir/usr/bin"
  cd "aegis-$pkgver"
  install -Dm644 contrib/systemd/aegis-controller.service contrib/systemd/aegis-controller-native.service \
    -t "$pkgdir/usr/lib/systemd/system"
  install -Dm644 contrib/systemd/controller.env.example -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  # The native unit runs as the user aegis-controller (the Tailscale operator, for the TLS certificate) with its own StateDirectory.
  printf 'u aegis-controller - "Aegis controller" /var/lib/aegis-controller\n' |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/sysusers.d/aegis-controller.conf"
  printf 'd /etc/aegis 0755 root root -\nd /etc/aegis/credentials 0700 root root -\n' |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/tmpfiles.d/aegis-controller.conf"
}
