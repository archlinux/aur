# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=divemakeup-bin
pkgver=0.12.0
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
sha256sums_x86_64=('560e02602469f19d32fffa476bca8fbcb0a3d531985464af4d7d4f8a31381e38')
sha256sums_aarch64=('cbac45f6f1ada071812e5d79cfeba71d9cd0eb1d90c6a8e2492ff5c52385b8b9')
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/web-casa/divemakeup/releases/download/v${pkgver}/DiveMakeup-${pkgver}-linux-arm64-preview.tar.gz")

# The payload is an already-stripped Go binary: stripping removes nothing but still
# rewrites the ELF container, so upstream's exact bytes are what gets installed.
options=('!strip' '!debug')

latestver() {
  curl -fsSL "https://api.github.com/repos/web-casa/divemakeup/releases/latest" |
    sed -nE 's/^ *"tag_name": *"v?([^"]+)",?$/\1/p'
}

package() {
  local _upstream_arch _src
  case "${CARCH}" in
    x86_64) _upstream_arch=amd64 ;;
    aarch64) _upstream_arch=arm64 ;;
  esac
  _src="DiveMakeup-${pkgver}-linux-${_upstream_arch}-preview"

  # Upstream ships the launcher as its only executable; the former peer
  # binaries are built into it.
  install -Dm755 "${_src}/dive-launcher" "${pkgdir}/opt/divemakeup/dive-launcher"
  install -d "${pkgdir}/usr/bin"
  ln -s /opt/divemakeup/dive-launcher "${pkgdir}/usr/bin/divemakeup"

  install -Dm644 "${_src}/com.webcasa.divemakeup.desktop" "${pkgdir}/usr/share/applications/com.webcasa.divemakeup.desktop"
  install -Dm644 "${_src}/divemakeup.png" "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/divemakeup.png"
  install -Dm644 "${_src}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${_src}/THIRD_PARTY_NOTICES.md" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
  install -Dm644 "${_src}/LINUX-PREVIEW.txt" "${pkgdir}/usr/share/doc/${pkgname}/LINUX-PREVIEW.txt"
}
