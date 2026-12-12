# Maintainer: mtnezm <https://aur.archlinux.org/account/mtnezm>

pkgname=kite-desktop-bin
_pkgname=kite
pkgver=0.20.0
pkgrel=1
pkgdesc="Desktop app of Kite, a modern Kubernetes dashboard (beta, prebuilt binary)"
arch=('x86_64')
url="https://github.com/kite-org/kite"
license=('Apache-2.0')
depends=(
  'glibc'
  'hicolor-icon-theme'
  'gtk3'
  'webkit2gtk-4.1'
  'libayatana-appindicator'
)
optdepends=(
  'kubectl: local kubectl terminal'
  'libsecret: store credentials in the system keyring'
)
provides=('kite-desktop')
conflicts=('kite-desktop')
options=('!strip' '!debug')
source=(
  "${_pkgname}-${pkgver}-linux-amd64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-amd64.tar.gz"
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/kite-org/kite/v${pkgver}/LICENSE"
)
noextract=("${_pkgname}-${pkgver}-linux-amd64.tar.gz")
sha256sums=('90926d23e9cbad98b2616e2290c9c5cf885bdc775cd71b249ba017ecbc057308'
            'c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')

prepare() {
  mkdir -p "${srcdir}/${_pkgname}-${pkgver}"
  bsdtar -xf "${srcdir}/${_pkgname}-${pkgver}-linux-amd64.tar.gz" -C "${srcdir}/${_pkgname}-${pkgver}"
}

package() {
  cd "${srcdir}/${_pkgname}-${pkgver}"

  # Same layout as upstream's .deb. Kite's built-in updater stays off because
  # it cannot write next to /opt/kite; updates come through the package.
  install -Dm755 kite             "${pkgdir}/opt/${_pkgname}/kite"
  install -Dm755 libghostty-vt.so "${pkgdir}/opt/${_pkgname}/libghostty-vt.so"
  install -Dm644 .mygo-files      "${pkgdir}/opt/${_pkgname}/.mygo-files"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/opt/${_pkgname}/kite" "${pkgdir}/usr/bin/kite"

  install -Dm644 kite.desktop "${pkgdir}/usr/share/applications/kite.desktop"
  install -Dm644 kite.png     "${pkgdir}/usr/share/icons/hicolor/512x512/apps/kite.png"
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
