# Maintainer: Junho <jjunho@gmail.com>
pkgname=ahnlab-safe-transaction-bin
pkgver=1.7.0.1
pkgrel=1
pkgdesc="AhnLab Safe Transaction (ASTx) Korean banking security daemon and firewall"
arch=('x86_64')
url="https://www.ahnlab.com/"
license=('LicenseRef-proprietary')
depends=(
  'dconf'
  'dmidecode'
  'ethtool'
  'glib2'
  'glibc'
  'hdparm'
  'libnetfilter_conntrack'
  'libnfnetlink'
  'libxml2'
  'net-tools'
  'nss'
  'sqlite'
  'zlib'
)
optdepends=(
  'cpuid: optional CPU serial number fingerprinting'
)
provides=('ahnlab-safe-transaction' 'astx')
conflicts=('ahnlab-safe-transaction' 'astx')
options=('!strip')
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.deb::https://safetx.ahnlab.com/master/linux/astx_u64.deb")
noextract=("${pkgname}-${pkgver}.deb")
sha256sums=('e755c3bdf54909e1f6ccd269e99ea08149a0d7b4e710dc91576dfbbff8209002')

prepare() {
  mkdir -p "${srcdir}/extracted"
  bsdtar -xf "${srcdir}/${pkgname}-${pkgver}.deb" -C "${srcdir}/extracted"
}

package() {
  bsdtar --no-same-owner -xf "${srcdir}/extracted/data.tar.xz" -C "${pkgdir}"

  # Arch Linux uses /usr/lib instead of /lib
  if [[ -f "${pkgdir}/lib/systemd/system/astxdaemon.service" ]]; then
    install -Dm644 "${pkgdir}/lib/systemd/system/astxdaemon.service" \
      "${pkgdir}/usr/lib/systemd/system/astxdaemon.service"
    rm -rf "${pkgdir}/lib"
  fi

  # Remove legacy Ubuntu Upstart config
  rm -rf "${pkgdir}/etc/init"

  # astx-ui RPATH expects bundled Qt5 at /opt/AhnLab/Qt/lib
  cp -dR --preserve=mode,timestamps "${pkgdir}/opt/AhnLab/ASTx/lib/Qt" "${pkgdir}/opt/AhnLab/Qt"

  # Marker file & permissions expected by astxdaemon
  touch "${pkgdir}/opt/AhnLab/ASTx/astxinst.dat"
  chmod 755 "${pkgdir}/etc/rc.d/init.d/astxdaemon"
  chmod 646 "${pkgdir}/opt/AhnLab/ASTx/ConfigFile/config.xml" 2>/dev/null || true
  chmod 757 "${pkgdir}/opt/AhnLab/ASTx/Logs"
  chmod 644 "${pkgdir}/opt/AhnLab/ASTx/license.txt" \
    "${pkgdir}/opt/AhnLab/ASTx/lib/Ambass/license.txt" 2>/dev/null || true
  chmod 755 "${pkgdir}/opt/AhnLab/ASTx/SUarez/bin/suarez" \
    "${pkgdir}/opt/AhnLab/ASTx/SUarez/client.sh" \
    "${pkgdir}/opt/AhnLab/ASTx/SUarez/tools/restoreu" 2>/dev/null || true

  # Standard Arch license location
  install -Dm644 "${pkgdir}/opt/AhnLab/ASTx/license.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
