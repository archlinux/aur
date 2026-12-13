# Maintainer: fix-undo <alejo.co@proton.me>
pkgname=alacritty-helix-bin
_pkgname=alacritty
pkgver=0.18.0.helix.1
_tag="v${pkgver/.helix./-helix.}"
pkgrel=1
pkgdesc='Alacritty terminal emulator with Helix modal navigation mode'
arch=('x86_64')
url='https://codeberg.org/alejo-c/alacritty'
license=('Apache-2.0' 'MIT')
depends=(
  'freetype2'
  'fontconfig'
  'glibc'
  'libgcc'
  'libxi'
  'libxcursor'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libxrandr'
)
optdepends=(
  'ncurses: for alacritty terminfo database'
)
provides=("${_pkgname}=${pkgver%%.helix.*}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')

source_x86_64=(
  "${pkgname}-${pkgver}-${CARCH}.tar.gz::${url}/releases/download/${_tag}/alacritty-helix-${_tag}-${CARCH}.tar.gz"
)
sha256sums_x86_64=('552780ec7895d0a4b1a3c62b5f4eacafc1cf0036f807893f572426d14bb89a5f')

package() {
  local dir="${srcdir}/alacritty-helix-${_tag}-${CARCH}"

  install -Dm755 "${dir}/alacritty" "${pkgdir}/usr/bin/alacritty"

  install -Dm644 "${dir}/Alacritty.desktop" \
    "${pkgdir}/usr/share/applications/Alacritty.desktop"
  install -Dm644 "${dir}/org.alacritty.Alacritty.appdata.xml" \
    "${pkgdir}/usr/share/metainfo/org.alacritty.Alacritty.appdata.xml"
  install -Dm644 "${dir}/alacritty-term.svg" \
    "${pkgdir}/usr/share/pixmaps/Alacritty.svg"

  install -Dm644 "${dir}/completions/alacritty.bash" \
    "${pkgdir}/usr/share/bash-completion/completions/alacritty"
  install -Dm644 "${dir}/completions/_alacritty" \
    "${pkgdir}/usr/share/zsh/site-functions/_alacritty"
  install -Dm644 "${dir}/completions/alacritty.fish" \
    "${pkgdir}/usr/share/fish/vendor_completions.d/alacritty.fish"

  install -Dm644 "${dir}/LICENSE-APACHE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
  install -Dm644 "${dir}/LICENSE-MIT" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
}
