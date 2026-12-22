# Maintainer: JageloR <jagelor@yandex.ru>
pkgname=kb-indicator-rs
pkgver=0.1.10
pkgrel=1
pkgdesc="Keyboard layout indicator in the tray for Wayland (LXQt/labwc); индикатор раскладки клавиатуры в трее"
arch=('x86_64' 'aarch64')
url="https://github.com/JageloR/kb-indicator-rs"
license=('MIT')
depends=('gcc-libs' 'libxkbcommon')
optdepends=('ttf-dejavu: шрифт по умолчанию для иконки раскладки' 'fontconfig: поиск шрифта по font.family через fc-match')
makedepends=('cargo')
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('88034271ff3cb13c72947a79062aba4705a202d7edc8ac787f51782f7e2cb1d8')

prepare() {
  cd "${pkgname}-${pkgver}"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "${pkgname}-${pkgver}"
  cargo build --frozen --release --locked
}

check() {
  cd "${pkgname}-${pkgver}"
  cargo test --frozen --release --locked
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 "target/release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
  # Пример конфига — не файл пакета: существующий не конфликтует при обновлении.
  install -Dm644 config.toml "${pkgdir}/etc/xdg/${pkgname}/config.toml.example"
  install -Dm644 "${pkgname}.desktop" "${pkgdir}/etc/xdg/autostart/${pkgname}.desktop"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 README.ru.md "${pkgdir}/usr/share/doc/${pkgname}/README.ru.md"
  install -Dm644 CHANGELOG.md "${pkgdir}/usr/share/doc/${pkgname}/CHANGELOG.md"
  install -Dm644 CHANGELOG.ru.md "${pkgdir}/usr/share/doc/${pkgname}/CHANGELOG.ru.md"
  install -Dm644 docs/DESIGN.md "${pkgdir}/usr/share/doc/${pkgname}/DESIGN.md"
}
