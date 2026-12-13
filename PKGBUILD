# Maintainer: Josh Ellithorpe <quest@mac.com>

pkgname=mytonwallet-appimage
pkgver=26.12.1
pkgrel=1
pkgdesc="Feature rich TON wallet"
provides=('mytonwallet')
conflicts=('mytonwallet')
arch=('x86_64')
depends=('fuse2')
url="https://mytonwallet.io/"
options=(!strip)
_desktop_name=mytonwallet.desktop
_filename=MyWallet-x86_64.AppImage
_srcname=MyWallet-${pkgver}-x86_64.AppImage
source=(
  "${_srcname}::https://github.com/mytonwallet-org/mytonwallet/releases/download/v${pkgver}/${_filename}"
)
sha256sums=('11ea9add9f7fc98d3c0ff3453d0fa1929bd757176347bcf104ccc3e2d01c4713')

prepare() {
  cd "${srcdir}"
  rm -rf squashfs-root
  chmod +x ${_srcname}
  ./${_srcname} --appimage-extract
  sed -i -e "s|Exec=.\+|Exec=env APPIMAGELAUNCHER_DISABLE=1 DESKTOPINTEGRATION=0 /usr/bin/MyWallet-x86_64.AppImage %U|" -e "/^StartupWMClass=/d" squashfs-root/${_desktop_name}
}

package() {
  echo "Starting install"
  install -Dm755 ${_srcname} "${pkgdir}"/usr/bin/${_filename}
  echo "Installing desktop launcher"
  install -Dm755 squashfs-root/${_desktop_name} "${pkgdir}"/usr/share/applications/${_desktop_name}
  echo "Installing icon"
  install -Dm644 squashfs-root/mytonwallet.png ${pkgdir}/usr/share/pixmaps/mytonwallet.png
}
