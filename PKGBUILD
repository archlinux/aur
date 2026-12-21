# Maintainer: Jefferson Ferreira-Ferreira <jecogeo@jecogeo.eu>

pkgname=lattes-manager-bin
pkgver=1.5.0
pkgrel=1
pkgdesc="Desktop application for managing Brazilian Lattes CVs and supporting documents"
arch=('x86_64')
url="https://github.com/NEPEM-UFSC/lattes_manager"
license=('MIT AND Apache-2.0')

depends=(
  'cairo'
  'dbus'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'libgcc'
  'libsoup3'
  'wayland'
  'webkit2gtk-4.1'
)

provides=('lattes-manager')
conflicts=('lattes-manager')

options=('!strip' '!debug')

source=(
  "${url}/releases/download/v${pkgver}/Lattes.Manager_${pkgver}_amd64.deb"
  "${pkgname}-${pkgver}.LICENSE::https://raw.githubusercontent.com/NEPEM-UFSC/lattes_manager/v${pkgver}/LICENSE"
  "${pkgname}-${pkgver}.pdfjs.LICENSE::https://raw.githubusercontent.com/NEPEM-UFSC/lattes_manager/v${pkgver}/ui/vendor/pdfjs/LICENSE"
)

noextract=("Lattes.Manager_${pkgver}_amd64.deb")

sha256sums=(
  'd74b7d28a02e1d4e17c9791a2a9ce63be1781cbf7a174292b054d3edeaf95c47'
  'cf9dc2fb89e14ea684c7c47cbb2a0c257f9abe66463f8dcd25634c55d0755bab'
  '0d542e0c8804e39aa7f37eb00da5a762149dc682d7829451287e11b938e94594'
)

prepare() {
  bsdtar -xf "Lattes.Manager_${pkgver}_amd64.deb" data.tar.gz
}

package() {
  bsdtar -xf "${srcdir}/data.tar.gz" -C "${pkgdir}"

  mv "${pkgdir}/usr/share/applications/Lattes Manager.desktop" \
    "${pkgdir}/usr/share/applications/lattes-manager.desktop"

  install -Dm644 "${srcdir}/${pkgname}-${pkgver}.LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}.pdfjs.LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/PDFJS-LICENSE"
}
