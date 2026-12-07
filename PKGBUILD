pkgname=gitcraft-bin
pkgver=0.1.66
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
sha256sums_x86_64=('c9b85ea3505b5b920a7b362fe631c25b7ab8a7b3771898803562bd8401cc7ab4')
sha256sums_aarch64=('b0b879f198a1992c3a826f0f78e12921c921b9ef5846d9c9480bb18960d2fa05')

package() {
  cp -a "${srcdir}/usr" "${pkgdir}/"
  mv "${pkgdir}/usr/share/licenses/git-craft" "${pkgdir}/usr/share/licenses/${pkgname}"
}
