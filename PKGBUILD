# Maintainer: Shawn Yeager <shawn@upshiftco.com>

pkgname=lazycamp-bin
pkgver=1.0.1
pkgrel=1
pkgdesc="A lazygit-style, keyboard-first terminal cockpit for Basecamp 5"
arch=('x86_64')
url="https://github.com/shawnyeager/lazycamp"
license=('MIT')
depends=('glibc' 'hicolor-icon-theme')
optdepends=(
  'basecamp-cli: reuse OAuth login and automatic token refresh'
  'xdg-utils: open Basecamp items and links in your browser'
)
provides=('lazycamp')
conflicts=('lazycamp')
options=('!strip' '!debug')
source=(
  "lazycamp-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/lazycamp-omarchy-linux-x86_64.tar.gz"
  "lazycamp.desktop"
)
sha256sums=(
  '70fde54f9701025e626c7648a3d156ffdabce56398bb9cfe6df55d8a93fa6b57'
  '6944bc13fdcfa6781455b6517742feb1299e5230a7bb5fc2cb7afa2afc0fafc7'
)

check() {
  local out
  out=$("${srcdir}/lazycamp-omarchy-linux-x86_64/lazycamp" version)
  [[ "$out" == "lazycamp ${pkgver} "* ]] || {
    printf 'unexpected version output: %s\n' "$out" >&2
    return 1
  }
}

package() {
  local bundle="${srcdir}/lazycamp-omarchy-linux-x86_64"

  install -Dm755 "${bundle}/lazycamp" "${pkgdir}/usr/bin/lazycamp"
  install -Dm644 "${srcdir}/lazycamp.desktop" "${pkgdir}/usr/share/applications/lazycamp.desktop"
  install -Dm644 "${bundle}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${bundle}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "${bundle}/assets/icon-256.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/lazycamp.png"
  install -Dm644 "${bundle}/assets/icon-logo-256.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/lazycamp-logo.png"
  install -Dm644 "${bundle}/assets/icon.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/lazycamp.svg"
  install -Dm644 "${bundle}/assets/icon-logo.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/lazycamp-logo.svg"
}
