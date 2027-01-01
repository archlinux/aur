# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=witty-bin
pkgver=0.0.16
pkgrel=1
pkgdesc="Fast, native terminal built for humans and AI agents, written in V (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://witty-terminal.github.io/"
license=('MIT')
depends=(
  'glib2'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'
  'libstdc++'
  'libx11'
  'libxcursor'
  'libxi'
  'libxrandr'
  'wayland'
)
optdepends=(
  'bash-completion: Bash completion support'
  'fish: Fish shell integration and completions'
  'nautilus-python: Nautilus file manager extension'
  'zsh: Zsh shell integration and completions'
)
provides=('witty')
conflicts=('witty')
options=('!debug' '!strip')
source_x86_64=("witty-${pkgver}-linux-x86_64.tar.gz::https://github.com/witty-terminal/witty/releases/download/${pkgver}/witty-linux-x86_64.tar.gz")
sha256sums_x86_64=('c8bafb57c507138a94693cb287d9d886de4354e182181557f5e7fa9e79b4167a')
source_aarch64=("witty-${pkgver}-linux-aarch64.tar.gz::https://github.com/witty-terminal/witty/releases/download/${pkgver}/witty-linux-aarch64.tar.gz")
sha256sums_aarch64=('7a705d5888076c170e5829fd28e460904d3d28a2dd22c6ef6cf73463020b094f')

package() {
  local root="${srcdir}/witty"

  install -Dm755 "${root}/bin/witty" "${pkgdir}/usr/bin/witty"
  if [[ -f "${root}/bin/wittyclient" ]]; then
    install -Dm755 "${root}/bin/wittyclient" "${pkgdir}/usr/bin/wittyclient"
  fi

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
    elif [[ -f "${srcdir}/witty-${pkgver}-${doc}" ]]; then
      install -Dm644 "${srcdir}/witty-${pkgver}-${doc}" "${pkgdir}/usr/share/licenses/${pkgname}/${doc}"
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
