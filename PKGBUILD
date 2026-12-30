# Maintainer: Mathieu Virbel <mat@txzone.net>

pkgname=greywatch-bin
pkgver=0.5.0
pkgrel=1
pkgdesc='Records the commands, file changes, network connections and prompts of AI coding agents'
arch=('x86_64')
url='https://github.com/GreyhavenHQ/greywatch'
license=('Apache-2.0 AND MIT AND (BSD-2-Clause OR GPL-2.0-only)')
depends=(
  'ca-certificates'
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
  'nftables'
  'nss'
  'polkit'
  'webkit2gtk-4.1'
)
provides=("greywatch=${pkgver}")
conflicts=('greywatch')
backup=('etc/greywatch/mitm-bypass.txt')
options=('!strip' '!debug')
install=greywatch.install
source=(
  "${url}/releases/download/v${pkgver}/greywatch-ubuntu-debian-amd64-${pkgver}.zip"
  'greywatch.sysusers'
)
sha256sums=('38a30e7817fc04684d180aa3987a8f86347e6091e02914a81a4104781f920b77'
            '7fcfe50eeb316e1fd80c610077900e689756b69019797f14e54dcbc7bde88940')

package() {
  bsdtar -xOf "greywatch-ubuntu-debian-amd64/greywatch_${pkgver}_amd64.deb" 'data.tar.*' |
    bsdtar -xpf - -C "${pkgdir}"

  install -Dm644 greywatch.sysusers "${pkgdir}/usr/lib/sysusers.d/greywatch.conf"

  install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
  mv "${pkgdir}"/usr/share/doc/greywatch/{LICENSE,NOTICE,THIRD-PARTY-LICENSES.txt} \
    "${pkgdir}/usr/share/licenses/${pkgname}/"
}
