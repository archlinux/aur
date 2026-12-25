# Maintainer: t0ggl <t0ggl@proton.me>

pkgname=dictate-linux
pkgver=1.1.0
pkgrel=1
pkgdesc='Local, real-time push-to-talk dictation for Linux Wayland'
arch=('x86_64')
url='https://github.com/t0ggl/dictate-linux'
license=('MIT')
depends=(
  'cairo'
  'gcc-libs'
  'glibc'
  'libevdev'
  'libpulse'
  'pango'
  'pipewire-audio'
  'wayland'
  'wireplumber'
  'wl-clipboard'
)
makedepends=(
  'cargo'
  'cmake'
  'gtk4'
  'libadwaita'
  'pkgconf'
)
optdepends=(
  'gtk4: required to run the dictate-settings GUI'
  'libadwaita: required to run the dictate-settings GUI'
  'sound-theme-freedesktop: optional audio cues on start, stop, and cancel'
  'wtype: fallback for paste shortcuts if compositor lacks virtual-keyboard support'
)
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7b80fc7db44be2dab98bbf045d3c87bcdecced19ee89281e2522de96474059f1')
options=('!lto')

prepare() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd "${pkgname}-${pkgver}"

  install -Dm755 "target/release/dictate" "${pkgdir}/usr/bin/dictate"
  install -Dm755 "target/release/dictate-settings" "${pkgdir}/usr/bin/dictate-settings"
  install -Dm644 "packaging/dictate-settings.desktop" \
    "${pkgdir}/usr/share/applications/dictate-settings.desktop"

  # Install the systemd user unit pointing at /usr/bin/dictate.
  install -Dm644 "systemd/dictate.service" \
    "${pkgdir}/usr/lib/systemd/user/dictate.service"
  sed -i 's|^ExecStart=.*|ExecStart=/usr/bin/dictate daemon|' \
    "${pkgdir}/usr/lib/systemd/user/dictate.service"

  install -Dm644 "config/config.example.toml" \
    "${pkgdir}/usr/share/doc/${pkgname}/config.example.toml"
  install -Dm644 "README.md" \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
