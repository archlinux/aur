# Maintainer: agony <27015 at riseup dot net>
# Contributor: maromnztt <mmanzotti at dc.uba.ar>

_name=plasmavantage
pkgname=plasma6-applets-plasmavantage
pkgver=0.31
pkgrel=1
pkgdesc='Plasmoid for KDE Plasma 6 for controlling certain features of Lenovo laptops'
arch=('any')
url="https://gitlab.com/Scias/${_name}"
license=('MPL-2.0')
depends=('bash' 'kirigami' 'knotifications' 'libplasma' 'plasma5support' 'plasma-workspace' 'polkit' 'qt6-declarative')
optdepends=('lenovolegionlinux-git: Additional features for Lenovo Legion laptops')
install="${pkgname}.install"
source=("${url}/-/archive/${pkgver}/${_name}-${pkgver}.tar.gz")
sha256sums=('0504cabaa347cc36e6f8827ca110549ed68181b916ff0cc9bf5e16bcc42932f5')

package() {
  cd "${_name}-${pkgver}/package"
  local _dir="${pkgdir}/usr/share/plasma/plasmoids/com.gitlab.scias.${_name}"
  install -d "${_dir}"
  cp -R assets contents metadata.json "${_dir}/"
  install -Dm644 contents/util/plasmavantage-noroot.service -t "${pkgdir}/usr/lib/systemd/system"
}
