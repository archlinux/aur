# Maintainer: Agildo Gomes da Silva <agomesdasilva99@gmail.com>
# Repositório: https://github.com/juglesbass/AgildoWin — etiqueta v${pkgver}.

pkgname=agildowin
_githubuser=juglesbass
_repo=AgildoWin

pkgver=0.1.1
pkgrel=1
pkgdesc="Native Rust window manager helper, LIFO minimize stack, Zen Mode, per-workspace layout, and Auto Game Mode for Hyprland 0.57+"
arch=("x86_64")
url="https://github.com/${_githubuser}/${_repo}"
license=("GPL-3.0-or-later")
depends=("gcc-libs" "glibc" "hyprland")
makedepends=("cargo")
optdepends=(
  "libnotify: notificações desktop ao ativar/desativar Game Mode e Modo Zen"
  "rofi: seletor interativo de janelas minimizadas (agildowin pick-minimized)"
  "agildodock: badges de Game Mode e Modo Zen na Barra Superior em tempo real"
)

_source_file="${_repo}-${pkgver}.tar.gz"
source=("${_source_file}::https://github.com/${_githubuser}/${_repo}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('2013d9ab42bb6732d61484cfe827456d88b33cc39753aaba4101bc298cecd8d9')

build() {
  cd "${srcdir}/${_repo}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features
}

check() {
  cd "${srcdir}/${_repo}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --all-features
}

package() {
  cd "${srcdir}/${_repo}-${pkgver}"
  install -Dm755 "target/release/agildowin" "${pkgdir}/usr/bin/agildowin"
  install -Dm644 "packaging/systemd/agildowin.service" "${pkgdir}/usr/lib/systemd/user/agildowin.service"
  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
