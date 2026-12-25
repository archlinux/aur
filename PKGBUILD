pkgname=gitcraft-bin
pkgver=0.1.80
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
sha256sums_x86_64=('16616113ceed60ce73ace01d40f75e84b574b9d57641685ccf2f0f4950a22939')
sha256sums_aarch64=('50a74eb5beb982ec664c8e7691398f1849f34d971313f74d83e82d20d87f90e7')

package() {
  cp -a "${srcdir}/usr" "${pkgdir}/"
  mv "${pkgdir}/usr/share/licenses/git-craft" "${pkgdir}/usr/share/licenses/${pkgname}"
}
