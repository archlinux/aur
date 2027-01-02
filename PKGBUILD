# Maintainer: Rotko Networks <ops@rotko.net>
pkgname=wlq-git
pkgver=0.1.0.r0.g0000000
pkgrel=1
pkgdesc="Remote into your Omarchy / Hyprland Wayland desktop over WebTransport/QUIC (server + native X11/Wayland client)"
arch=('x86_64' 'aarch64')
url="https://github.com/rotkonetworks/wlq"
license=('MIT' 'Apache-2.0')
depends=('opus' 'gcc-libs')
makedepends=('cargo' 'git' 'pkgconf')
optdepends=(
  'openssh: SSH wlq.info bootstrap for wlq-connect'
  'pipewire: desktop audio streaming via pw-record'
  'hyprland: Wayland compositor (Omarchy default)'
  'sway: alternative wlroots Wayland compositor'
)
provides=('wlq')
conflicts=('wlq' 'wlq-bin')
install='wlq-git.install'
source=("${pkgname}::git+https://github.com/rotkonetworks/wlq.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${pkgname}"
  printf "0.1.0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "${srcdir}/${pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${srcdir}/${pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --bin wlq --bin wlq-view
}

check() {
  cd "${srcdir}/${pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "${srcdir}/${pkgname}"
  install -Dm755 target/release/wlq "${pkgdir}/usr/bin/wlq"
  install -Dm755 target/release/wlq-view "${pkgdir}/usr/bin/wlq-view"
  install -Dm755 scripts/wlq-connect "${pkgdir}/usr/bin/wlq-connect"
  install -Dm644 contrib/systemd/wlq.service "${pkgdir}/usr/lib/systemd/user/wlq.service"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 LICENSE-MIT "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
