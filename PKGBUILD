pkgname=gitcraft-bin
pkgver=0.1.69
pkgrel=1
pkgdesc='A graphical Git client (prebuilt release)'
arch=('x86_64' 'aarch64')
url='https://github.com/ThyMystifiedSky/GitCraft'
license=('GPL-3.0-only')
depends=(
  'gcc-libs'
  'git>=2.38'
  'glibc'
  'hicolor-icon-theme'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
)
optdepends=(
  'git-lfs: Git Large File Storage support'
  'openssh: Git access over SSH'
  'vulkan-icd-loader: Vulkan rendering (requires a compatible Vulkan driver)'
  'xdg-desktop-portal: desktop integration and native file dialogs'
  'xdg-utils: open links in the default browser'
)
provides=("gitcraft=${pkgver}")
conflicts=('gitcraft')
# Keep upstream symbols for crash reports and avoid a separate debug package.
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/git-craft-${pkgver}-1.x86_64.rpm")
source_aarch64=("${url}/releases/download/v${pkgver}/git-craft-${pkgver}-1.aarch64.rpm")
sha256sums_x86_64=('fcda05c7bf1598ec1a2e2fbd2f657572070713d82e52a7d97e7e6d5ac721cdfd')
sha256sums_aarch64=('0ff18d617c7e48ba235b1e8e826ddfb307c4fcd4e3532473619a4abb1255c5a6')

package() {
  cp -a "${srcdir}/usr" "${pkgdir}/"
  mv "${pkgdir}/usr/share/licenses/git-craft" "${pkgdir}/usr/share/licenses/${pkgname}"
}
