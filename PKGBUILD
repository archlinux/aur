# Maintainer: fix-undo <alejo.co@proton.me>
pkgname=yazi-helix-bin
_pkgname=yazi
pkgver=26.9.1.helix.1
_tag="v${pkgver/.helix./-helix.}"
pkgrel=1
pkgdesc='Yazi terminal file manager with Helix keybindings and motions'
arch=('x86_64')
url='https://codeberg.org/alejo-c/yazi'
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=(
  'ttf-font-nerd: for icons'
  'ffmpeg: for video thumbnails'
  '7zip: for archive extraction and preview'
  'jq: for JSON preview'
  'poppler: for PDF preview'
  'fd: for file searching'
  'ripgrep: for file content searching'
  'fzf: for quick file subtree navigation'
  'zoxide: for historical directories navigation'
  'resvg: for SVG preview'
  'imagemagick: for image and font preview'
  'xclip: for X11 clipboard support'
  'xsel: for X11 clipboard support'
  'wl-clipboard: for Wayland clipboard support'
  'chafa: for ASCII image preview as fallback'
  'git: for Yazi package management'
)
provides=("${_pkgname}=${pkgver%%.helix.*}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')

source_x86_64=(
  "${pkgname}-${pkgver}-${CARCH}.tar.gz::${url}/releases/download/${_tag}/yazi-helix-${_tag}-${CARCH}.tar.gz"
)
sha256sums_x86_64=('e98b6e91c08d607319140113cd1cd3faaa78cd592cc4a7180fdd42f7a3c94d4a')

package() {
  local dir="${srcdir}/yazi-helix-${_tag}-${CARCH}"

  install -Dm755 "${dir}/yazi" "${pkgdir}/usr/bin/yazi"

  install -Dm644 "${dir}/yazi.desktop" \
    "${pkgdir}/usr/share/applications/yazi.desktop"
  install -Dm644 "${dir}/logo.png" \
    "${pkgdir}/usr/share/pixmaps/yazi.png"

  install -Dm644 "${dir}/completions/yazi.bash" \
    "${pkgdir}/usr/share/bash-completion/completions/yazi"
  install -Dm644 "${dir}/completions/_yazi" \
    "${pkgdir}/usr/share/zsh/site-functions/_yazi"
  install -Dm644 "${dir}/completions/yazi.fish" \
    "${pkgdir}/usr/share/fish/vendor_completions.d/yazi.fish"

  install -Dm644 "${dir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
