# Maintainer: Fabio Di Stasio <info@fabiodistasio.it>
pkgname=antares-sql-bin
_appname=Antares
pkgver=1.0.0
pkgrel=1
pkgdesc="A modern, fast and productivity driven SQL client with a focus in UX"
arch=('x86_64')
url="https://antares-sql.app"
license=('MIT')
depends=('gtk3' 'nss' 'alsa-lib' 'libxss' 'libxtst' 'libnotify' 'libsecret'
         'at-spi2-core' 'util-linux-libs' 'xdg-utils')
provides=("antares-sql=${pkgver}")
conflicts=('antares-sql')
options=('!strip' '!debug')
source=("${_appname}-${pkgver}.deb::https://github.com/antares-sql/antares/releases/download/v${pkgver}/${_appname}-${pkgver}-linux_amd64.deb"
        "LICENSE-${pkgver}::https://raw.githubusercontent.com/antares-sql/antares/v${pkgver}/LICENSE")
sha256sums=('fc58659fd08519cb8fc0e48d5d1c60bf8cdde2259f6c946cf8bcd9e818ca82c9'
            '7b960bb0bed7d2228b6a8a879558c97906cc041ab14ab1d1089959902f386613')

package() {
  bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}"
  install -d "${pkgdir}/usr/bin"
  ln -s "/opt/${_appname}/antares" "${pkgdir}/usr/bin/antares"
  chmod 4755 "${pkgdir}/opt/${_appname}/chrome-sandbox"
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
