# Maintainer: cosct
# AUR binary package: installs the native GPUI/CLI zst produced by
# scripts/build-arch-bundle.sh. Release automation fills the checksum.
pkgname=pdf-compressor-bin
pkgver=1.0.0
pkgrel=1
pkgdesc='Local-first native GPUI PDF compressor with a shared Rust engine and headless CLI'
arch=('x86_64')
url='https://github.com/cosct/pdf-compressor'
license=('MIT' 'Apache-2.0' 'ISC' 'Zlib' 'BSD' 'custom:IJG')
# Direct ELF dependencies: libc/libm, libgcc_s, libxcb, libxkbcommon{,-x11}.
# GPUI also loads Wayland, fontconfig/freetype and GPU backends at runtime.
# Recheck the final release ELF when upgrading GPUI; no WebKit/GTK webview.
depends=(
  'glibc'
  'gcc-libs'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
  'fontconfig'
  'freetype2'
  'vulkan-icd-loader'
  'libglvnd'
  'hicolor-icon-theme'
)
optdepends=(
  'libnotify: desktop notifications for the right-click quick-compress mode'
  'xdg-desktop-portal: native file dialogs and desktop integration'
  'vulkan-driver: GPU rendering with the Vulkan backend'
  'ttf-dejavu: fallback fonts'
)
makedepends=('libarchive')
provides=('pdf-compressor')
conflicts=('pdf-compressor')
# Keep the verified release binaries byte-identical.
options=(!strip !debug)
source=("${pkgname}-${pkgver}.pkg.tar.zst::${url}/releases/download/v${pkgver}/pdf-compressor_${pkgver}_amd64.pkg.tar.zst")
# Template placeholder only; release automation must replace this checksum.
sha256sums=('01da5b20b777887609f66bb8eeb634ce8c0c8362447a1ea4b49460ddb1704524')

package() {
  cd "${srcdir}"
  # Copy the package payload, never the outer package manager metadata.
  cp -a usr "${pkgdir}/"
}
