# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=witty-bin
pkgver=0.0.10
pkgrel=1
pkgdesc="Fast, feature-rich, cross-platform terminal emulator written in V (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://witty-terminal.github.io/"
license=('MIT')
depends=(
  'freetype2'
  'gcc-libs'
  'glib2'
  'glibc'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxrandr'
)
optdepends=(
  'bash-completion: Bash completion support'
  'fish: Fish shell integration and completions'
  'wayland: Wayland session support'
  'zsh: Zsh shell integration and completions'
)
provides=('witty')
conflicts=('witty')
source_x86_64=("witty-${pkgver}-linux-x86_64.tar.gz::https://github.com/witty-terminal/witty/releases/download/${pkgver}/witty-linux-x86_64.tar.gz")
sha256sums_x86_64=('12ed7c323d42440854e1bf849328f95e7c4d0eeb8f6876b1e4c67b6e2dbf91c3')
source_aarch64=("witty-${pkgver}-linux-aarch64.tar.gz::https://github.com/witty-terminal/witty/releases/download/${pkgver}/witty-linux-aarch64.tar.gz")
sha256sums_aarch64=('46a35e63e9a41699d0b38081ac1a3960377cd9b6a536029b3b65ee30c3d8afaa')

package() {
  local root="${srcdir}/witty"

  install -Dm755 "${root}/bin/witty" "${pkgdir}/usr/bin/witty"

  if [[ -d "${root}/lib" ]]; then
    install -dm755 "${pkgdir}/usr/lib"
    cp -a "${root}/lib/." "${pkgdir}/usr/lib/"
  fi

  if [[ -d "${root}/include" ]]; then
    install -dm755 "${pkgdir}/usr/include"
    cp -a "${root}/include/." "${pkgdir}/usr/include/"
  fi

  if [[ -d "${root}/share" ]]; then
    install -dm755 "${pkgdir}/usr/share"
    cp -a "${root}/share/." "${pkgdir}/usr/share/"
  fi

  for doc in LICENSE NOTICE; do
    if [[ -f "${root}/${doc}" ]]; then
      install -Dm644 "${root}/${doc}" "${pkgdir}/usr/share/licenses/${pkgname}/${doc}"
    elif [[ -f "${root}/share/licenses/witty/${doc}" ]]; then
      install -Dm644 "${root}/share/licenses/witty/${doc}" "${pkgdir}/usr/share/licenses/${pkgname}/${doc}"
    fi
  done

  for desktop in "${pkgdir}"/usr/share/applications/*.desktop; do
    [[ -f "$desktop" ]] || continue
    sed -i 's|/home/runner/work/_temp/witty|/usr|g' "$desktop"
  done

  for pc in "${pkgdir}"/usr/share/pkgconfig/*.pc; do
    [[ -f "$pc" ]] || continue
    sed -i 's|/home/runner/work/_temp/witty|/usr|g' "$pc"
  done
}
