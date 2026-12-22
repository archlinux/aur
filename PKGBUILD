# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=divemakeup-bin
pkgver=0.7.12
pkgrel=1
pkgdesc="Real-time visual desktop tutor and AI computer-use companion (Linux preview)"
arch=('x86_64' 'aarch64')
url="https://dive.makeup"
license=('Apache-2.0')
# The UI opens its toolkit with dlopen, which namcap's dependency scan cannot see.
depends=('gtk4')
optdepends=('vulkan-loader: Vulkan rendering backend for the native UI')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")

source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/web-casa/divemakeup/releases/download/v${pkgver}/DiveMakeup-${pkgver}-linux-amd64-preview.tar.gz")
sha256sums_x86_64=('1c28845bfd44c1ec56bfd5261e4132b593700ab7d630ab8afe1dcb7c77fddb10')
sha256sums_aarch64=('7155c896b32f0f569960b270cb0bc32785b4a2e0d069763bf2e7c404f3af1ef5')
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/web-casa/divemakeup/releases/download/v${pkgver}/DiveMakeup-${pkgver}-linux-arm64-preview.tar.gz")

# The payload is already-stripped Go binaries: stripping removes nothing but still
# rewrites the ELF containers, so upstream's exact bytes are what gets installed.
options=('!strip' '!debug')

latestver() {
  curl -fsSL "https://api.github.com/repos/web-casa/divemakeup/releases/latest" |
    sed -nE 's/^ *"tag_name": *"v?([^"]+)",?$/\1/p'
}

package() {
  local _upstream_arch _src _bin
  case "${CARCH}" in
    x86_64) _upstream_arch=amd64 ;;
    aarch64) _upstream_arch=arm64 ;;
  esac
  _src="DiveMakeup-${pkgver}-linux-${_upstream_arch}-preview"

  # dive-launcher resolves its peers from its own executable directory, so the
  # whole process family must stay together.
  for _bin in dive dive-launcher dive-broker dive-approval dive-supervisor dive-runtime dive-mcp; do
    install -Dm755 "${_src}/${_bin}" "${pkgdir}/opt/divemakeup/${_bin}"
  done
  install -d "${pkgdir}/usr/bin"
  ln -s /opt/divemakeup/dive-launcher "${pkgdir}/usr/bin/divemakeup"

  install -Dm644 "${_src}/com.webcasa.divemakeup.desktop" "${pkgdir}/usr/share/applications/com.webcasa.divemakeup.desktop"
  install -Dm644 "${_src}/divemakeup.png" "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/divemakeup.png"
  install -Dm644 "${_src}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${_src}/THIRD_PARTY_NOTICES.md" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
  install -Dm644 "${_src}/LINUX-PREVIEW.txt" "${pkgdir}/usr/share/doc/${pkgname}/LINUX-PREVIEW.txt"
}
