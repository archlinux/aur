# Maintainer: jaoppb <https://github.com/jaoppb>
# Builds the head of the main branch of Aegis. pkgver comes from pkgver() below.
pkgbase=aegis-git
pkgname=(aegis-git aegis-agent-git aegis-controller-git)
pkgver=0.1.0.r0.g0000000
pkgrel=1
pkgdesc='GitOps for Docker Compose stacks: the CLI, the host agent and the controller'
arch=(x86_64 aarch64)
url='https://github.com/jaoppb/aegis'
license=(Apache-2.0)
makedepends=(cargo git)
options=(!lto)
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd aegis
  git describe --long --tags --match 'v[0-9]*' | sed 's/^v//; s/\([^-]*-g\)/r\1/; s/-/./g'
}

prepare() {
  cd aegis
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd aegis
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release -p aegis-gitops -p aegis-gitops-agent -p aegis-gitops-controller
  # The CLI writes its own completions and man pages from its command line definition.
  mkdir -p gen/man1
  target/release/aegis completions bash > gen/aegis
  target/release/aegis completions zsh > gen/_aegis
  target/release/aegis completions fish > gen/aegis.fish
  target/release/aegis man --dir gen/man1
}

package_aegis-git() {
  pkgdesc='Command line to validate, diff, sync and bootstrap GitOps stacks'
  provides=(aegis)
  conflicts=(aegis)
  optdepends=('docker: aegis bootstrap installs the agent and controller as containers')
  cd aegis
  install -Dm755 target/release/aegis -t "$pkgdir/usr/bin"
  install -Dm644 gen/aegis "$pkgdir/usr/share/bash-completion/completions/aegis"
  install -Dm644 gen/_aegis "$pkgdir/usr/share/zsh/site-functions/_aegis"
  install -Dm644 gen/aegis.fish "$pkgdir/usr/share/fish/vendor_completions.d/aegis.fish"
  install -Dm644 gen/man1/*.1 -t "$pkgdir/usr/share/man/man1"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}

package_aegis-agent-git() {
  pkgdesc='Host agent that converges Docker Compose stacks to the repository'
  provides=(aegis-agent)
  conflicts=(aegis-agent)
  depends=(git docker docker-compose sops tailscale)
  cd aegis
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

package_aegis-controller-git() {
  pkgdesc='Controller that fetches the repository and tells the agents what to run'
  provides=(aegis-controller)
  conflicts=(aegis-controller)
  depends=(git tailscale)
  cd aegis
  install -Dm755 target/release/aegis-controller -t "$pkgdir/usr/bin"
  install -Dm644 contrib/systemd/aegis-controller.service contrib/systemd/aegis-controller-native.service \
    -t "$pkgdir/usr/lib/systemd/system"
  install -Dm644 contrib/systemd/controller.env.example -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  # The native unit runs as a DynamicUser with its own StateDirectory; only the env file and credentials directories are needed.
  printf 'd /etc/aegis 0755 root root -\nd /etc/aegis/credentials 0700 root root -\n' |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/tmpfiles.d/aegis-controller.conf"
}
