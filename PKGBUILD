# Maintainer: loxley <linuxsysop+aur@gmail.com>

pkgname=conduit-desktop-bin
_pkgname=conduit-desktop
pkgver=0.2.3
pkgrel=1
pkgdesc="Native desktop client for Open WebUI, model endpoints and self-hosted agents"
arch=('x86_64')
url="https://github.com/cogwheel0/conduit"
license=('GPL-3.0-only')
depends=(
  'ca-certificates'
  'gcc-libs'
  'glib2'
  'glibc'
  'gtk3'
  'libsoup3'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'webkit2gtk-4.1'
)
optdepends=(
  'libglvnd: EGL rendering'
  'vulkan-icd-loader: Vulkan rendering'
  'xdg-utils: open links and files with desktop applications'
)
provides=('conduit-desktop')
conflicts=('conduit-desktop')
options=('!strip' '!debug')
_source="${_pkgname}_${pkgver}-1_amd64.deb"
source_x86_64=("${url}/releases/download/desktop-v${pkgver}/${_source}")
sha256sums_x86_64=('48a1ad416e3cb35bbfa12cc1cf3b0ada2ddc3df5f32463bd3d92b2453e0ecd3d')

package() {
  bsdtar -xOf "${srcdir}/${_source}" data.tar.gz | bsdtar -xf - -C "${pkgdir}"
  install -Dm644 "${pkgdir}/usr/share/doc/conduit-desktop/copyright" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
