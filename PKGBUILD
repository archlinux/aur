# Maintainer: jaoppb <https://github.com/jaoppb>
# Builds a release of Aegis from its source tarball. `just arch-update <version>` bumps pkgver and the checksum.
pkgbase=aegis
pkgname=(aegis aegis-agent aegis-controller)
pkgver=0.2.2
pkgrel=1
pkgdesc='GitOps for Docker Compose stacks: the CLI, the host agent and the controller'
arch=(x86_64 aarch64)
url='https://github.com/jaoppb/aegis'
license=(Apache-2.0)
makedepends=(cargo)
options=(!lto)
source=("$pkgbase-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('246d8153d40ccbb23278dce4e4b57362692a08bf5d30c625a19a0fec1013f668')

prepare() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release -p aegis-gitops -p aegis-gitops-agent -p aegis-gitops-controller
  # The CLI writes its own completions and man pages from its command line definition.
  mkdir -p gen/man1
  target/release/aegis completions bash > gen/aegis
  target/release/aegis completions zsh > gen/_aegis
  target/release/aegis completions fish > gen/aegis.fish
  target/release/aegis man --dir gen/man1
}

package_aegis() {
  pkgdesc='Command line to validate, diff, sync and bootstrap GitOps stacks'
  optdepends=('docker: aegis bootstrap installs the agent and controller as containers')
  cd "$pkgbase-$pkgver"
  install -Dm755 target/release/aegis -t "$pkgdir/usr/bin"
  install -Dm644 gen/aegis "$pkgdir/usr/share/bash-completion/completions/aegis"
  install -Dm644 gen/_aegis "$pkgdir/usr/share/zsh/site-functions/_aegis"
  install -Dm644 gen/aegis.fish "$pkgdir/usr/share/fish/vendor_completions.d/aegis.fish"
  install -Dm644 gen/man1/*.1 -t "$pkgdir/usr/share/man/man1"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_aegis-agent() {
  pkgdesc='Host agent that converges Docker Compose stacks to the repository'
  depends=(git docker docker-compose sops tailscale)
  cd "$pkgbase-$pkgver"
  install -Dm755 target/release/aegis-agent -t "$pkgdir/usr/bin"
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

package_aegis-controller() {
  pkgdesc='Controller that fetches the repository and tells the agents what to run'
  depends=(git tailscale)
  cd "$pkgbase-$pkgver"
  install -Dm755 target/release/aegis-controller -t "$pkgdir/usr/bin"
  install -Dm644 contrib/systemd/aegis-controller.service contrib/systemd/aegis-controller-native.service \
    -t "$pkgdir/usr/lib/systemd/system"
  install -Dm644 contrib/systemd/controller.env.example -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  # The native unit runs as a DynamicUser with its own StateDirectory; only the env file and credentials directories are needed.
  printf 'd /etc/aegis 0755 root root -\nd /etc/aegis/credentials 0700 root root -\n' |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/tmpfiles.d/aegis-controller.conf"
}
