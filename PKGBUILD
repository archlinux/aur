# Maintainer: jaoppb <https://github.com/jaoppb>
# Installs the static musl binaries of an Aegis release. `just arch-update <version>` bumps pkgver and the checksums.
pkgbase=aegis-bin
pkgname=(aegis-bin aegis-agent-bin aegis-controller-bin)
pkgver=0.2.3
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
sha256sums=('a11bb6f8145d861a4d1b1a4f2989a154607d7e0a4828891782d73fb2753818a7')
sha256sums_x86_64=('58ceb884183bc7e233a15d74108cf420a78d41f78769ec355f536e579b67698f')
sha256sums_aarch64=('422eb50c3573c16d144ec723ce4e8784692cf0f8579e5c0a2dc25d59b44224cd')

package_aegis-bin() {
  pkgdesc='Command line to validate, diff, sync and bootstrap GitOps stacks'
  provides=(aegis)
  conflicts=(aegis)
  optdepends=('docker: aegis bootstrap installs the agent and controller as containers')
  cd "aegis-v$pkgver-$CARCH-unknown-linux-musl"
  install -Dm755 aegis -t "$pkgdir/usr/bin"
  cp -r share "$pkgdir/usr/share"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_aegis-agent-bin() {
  pkgdesc='Host agent that converges Docker Compose stacks to the repository'
  provides=(aegis-agent)
  conflicts=(aegis-agent)
  depends=(git docker docker-compose sops tailscale)
  install -Dm755 "aegis-v$pkgver-$CARCH-unknown-linux-musl/aegis-agent" -t "$pkgdir/usr/bin"
  cd "aegis-$pkgver"
  install -Dm644 contrib/systemd/aegis-agent.service contrib/systemd/aegis-agent-native.service \
    -t "$pkgdir/usr/lib/systemd/system"
  install -Dm644 contrib/systemd/agent.env.example -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  # The native unit runs as the user aegis, which needs the docker group to drive Compose.
  printf 'u aegis - "Aegis agent" /var/lib/aegis\nm aegis docker\n' |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/sysusers.d/aegis-agent.conf"
  printf 'd /etc/aegis 0755 root root -\nd /etc/aegis/credentials 0700 root root -\nd /var/lib/aegis 0750 aegis aegis -\n' |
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
  # The native unit runs as a DynamicUser with its own StateDirectory; only the env file and credentials directories are needed.
  printf 'd /etc/aegis 0755 root root -\nd /etc/aegis/credentials 0700 root root -\n' |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/tmpfiles.d/aegis-controller.conf"
}
