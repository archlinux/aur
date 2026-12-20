# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ltsp
pkgver=23.02
pkgrel=1
pkgdesc="Linux Terminal Server Project, network boot many clients from one installation"
arch=('any')
url="https://ltsp.org"
license=('GPL-3.0-or-later')
depends=('bash' 'busybox' 'openssh' 'procps-ng' 'python' 'systemd')
makedepends=('go-md2man')
optdepends=('dnsmasq: serve DHCP, TFTP and DNS to clients'
            'dracut: build a client initramfs that LTSP can hook into'
            'ethtool: tune client network cards'
            'gtk3: graphical dialogs on clients'
            'ipxe: boot loader binaries for clients'
            'man-db: show the built-in help'
            'nfs-utils: export the client image over NFS'
            'python-gobject: graphical dialogs on clients'
            'squashfs-tools: create client images'
            'sshfs: mount home directories over SSH')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/ltsp/ltsp/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('ab4fde4be5ccbdfaa2a01845b634fbe85d1e1b1c3ce2cb1736ee040a21b2d641')

build() {
  cd "${pkgname}-${pkgver}/docs"
  ./Makefile.sh ./
}

package() {
  cd "${pkgname}-${pkgver}"
  install -dm755 "${pkgdir}/usr/share" "${pkgdir}/usr/bin" "${pkgdir}/etc/ltsp"
  cp -a --no-preserve=ownership ltsp "${pkgdir}/usr/share/ltsp"
  sed -i "s/^\(_VERSION=\).*/\1'${pkgver}'/" "${pkgdir}/usr/share/ltsp/ltsp"
  ln -s ../share/ltsp/ltsp "${pkgdir}/usr/bin/ltsp"
  install -Dm644 ltsp/common/service/ltsp.service -t "${pkgdir}/usr/lib/systemd/system"
  local _page
  for _page in docs/man/man*/*; do
    install -Dm644 "${_page}" "${pkgdir}/usr/share/man/man${_page##*.}/${_page##*/}"
  done
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}
