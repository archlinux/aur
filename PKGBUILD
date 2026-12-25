# Maintainer: AkiraLyu <akira.uestc@gmail.com>

pkgname=knap-bin
_pkgname=knap
pkgver=0.1.0
pkgrel=1
pkgdesc='Ultra-lightweight pure-Rust native Obsidian-flavored Markdown previewer with CJK+Latin Knuth-Plass line breaking'
arch=('x86_64')
url='https://github.com/AkiraLyu/knap'
license=('MIT')
depends=(
  'fontconfig'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
)
optdepends=(
  'wayland: Wayland display support'
  'libxkbcommon: Wayland keyboard input'
  'libx11: X11 display support'
  'noto-fonts-cjk: recommended CJK serif and sans-serif fonts'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=(
  'knap.desktop'
  'knap.svg'
  'LICENSE'
)
source_x86_64=(
  "${_pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/knap-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz"
)
sha256sums=('7db7b0733f7231b741aad707d2b95f54c9a3e164878560dc66b1fe4dc85dff91'
            '9eb21abb6cd66c30301f5c72af63b4bed25bfbd45ddae8ff60fce2e94eccaac4'
            '882b7c010a62c1b1ba644153319163abb7d3c673732e685a39334de5dcd66536')
sha256sums_x86_64=('81ae4504d6e6c48681125354af4039093b28aa1233d7cd389e40e103d35d1591')

package() {
  local _dir="knap-v${pkgver}-x86_64-unknown-linux-gnu"

  install -Dm755 "${srcdir}/${_dir}/knap" "${pkgdir}/usr/bin/knap"
  install -Dm644 "${srcdir}/${_dir}/README.md" "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -Dm644 "${srcdir}/knap.desktop" "${pkgdir}/usr/share/applications/knap.desktop"
  install -Dm644 "${srcdir}/knap.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/knap.svg"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
