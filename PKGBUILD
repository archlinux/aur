# Maintainer: David Newhall II <captain at golift dot io>
# Maintainer: Donald Webster <fryfrog at gmail dot com>

pkgname='notifiarr-bin'
appname='notifiarr'
pkgver=0.10.1
pkgrel=1
pkgdesc='Official Client for Notifiarr.com'
url='https://notifiarr.com'
arch=('x86_64' 'armhf' 'armv7h' 'aarch64' 'i686' 'pentium4')
license=('MIT')
provides=('notifiarr')
makedepends=('go' 'gzip')
options=('!strip')
backup=('etc/notifiarr/notifiarr.conf')
install=notifiarr.install
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Notifiarr/notifiarr/archive/refs/tags/v0.10.1.tar.gz")
sha256sums=('7aabd51c61cf79d728412f2c326409f63b7adedeb293dfd28c74ffd741ce585f')
source_x86_64=("${pkgname}-${pkgver}.x86_64.gz::https://github.com/Notifiarr/notifiarr/releases/download/v0.10.1/notifiarr.amd64.linux.gz")
source_armhf=("${pkgname}-${pkgver}.armhf.gz::https://github.com/Notifiarr/notifiarr/releases/download/v0.10.1/notifiarr.arm.linux.gz")
source_armv7h=("${pkgname}-${pkgver}.armv7h.gz::https://github.com/Notifiarr/notifiarr/releases/download/v0.10.1/notifiarr.arm.linux.gz")
source_aarch64=("${pkgname}-${pkgver}.aarch64.gz::https://github.com/Notifiarr/notifiarr/releases/download/v0.10.1/notifiarr.arm64.linux.gz")
source_i686=("${pkgname}-${pkgver}.i686.gz::https://github.com/Notifiarr/notifiarr/releases/download/v0.10.1/notifiarr.386.linux.gz")
source_pentium4=("${pkgname}-${pkgver}.pentium4.gz::https://github.com/Notifiarr/notifiarr/releases/download/v0.10.1/notifiarr.386.linux.gz")
sha256sums_x86_64=('24e5911468703c5946a7b11b770c31d27fe2832776d33d4ccc62b0f71c45b59a')
sha256sums_armhf=('314f5f04deb53559692a62d716be085f96ad3d0d35f627c1ed5355b9ea455814')
sha256sums_armv7h=('314f5f04deb53559692a62d716be085f96ad3d0d35f627c1ed5355b9ea455814')
sha256sums_aarch64=('dce35023927de7a7b8bf10cd855a0b729dabd77636e5eb27ff5355ec45eec7e0')
sha256sums_i686=('b2d4027d8b69ddbc9fb6383b47de636b310c376cad51a25c357f0d846b180aa4')
sha256sums_pentium4=('b2d4027d8b69ddbc9fb6383b47de636b310c376cad51a25c357f0d846b180aa4')

build() {
  cd "${appname}-${pkgver}"
  go run github.com/davidnewhall/md2roff@v0.0.1 --manual "${appname}" --version "${pkgver}" --date "$(date -u +%Y-%m-%d)" README.md
  go run github.com/davidnewhall/md2roff@v0.0.1 --manual "${appname}" --version "${pkgver}" --date "$(date -u +%Y-%m-%d)" examples/MANUAL.md
  gzip -9nf examples/MANUAL
  mv examples/MANUAL.gz "${appname}.1.gz"
}

package() {
  install -D -m 755 "${pkgname}-${pkgver}.${CARCH}" "${pkgdir}/usr/bin/${appname}"
  cd "${appname}-${pkgver}"
  install -d -m 755 "${pkgdir}/usr/share/licenses/${appname}" "${pkgdir}/usr/share/doc/${appname}" "${pkgdir}/usr/share/applications" "${pkgdir}/etc/${appname}" "${pkgdir}/var/log/${appname}"
  install -D -m 644 "examples/${appname}.conf.example" "${pkgdir}/etc/${appname}/${appname}.conf"
  install -D -m 644 "examples/${appname}.conf.example" "${pkgdir}/etc/${appname}/${appname}.conf.example"
  install -D -m 644 LICENSE "${pkgdir}/usr/share/licenses/${appname}/LICENSE"
  install -D -m 644 examples/MANUAL.html "${pkgdir}/usr/share/doc/${appname}/notifiarr_manual.html"
  install -D -m 644 README.html "${pkgdir}/usr/share/doc/${appname}/README.html"
  install -D -m 644 examples/compose.yml "${pkgdir}/usr/share/doc/${appname}/compose.yml"
  install -D -m 644 examples/prometheus.yml "${pkgdir}/usr/share/doc/${appname}/prometheus.yml"
  install -D -m 644 examples/dashboard.json "${pkgdir}/usr/share/doc/${appname}/dashboard.json"
  install -D -m 644 "examples/${appname}.conf.example" "${pkgdir}/usr/share/doc/${appname}/${appname}.conf.example"
  install -D -m 644 "frontend/public/${appname}.png" "${pkgdir}/usr/share/doc/${appname}/${appname}.png"
  install -D -m 644 "${appname}.1.gz" "${pkgdir}/usr/share/man/man1/${appname}.1.gz"
  install -D -m 644 "init/linux/deb/usr/share/applications/${appname}.desktop" "${pkgdir}/usr/share/applications/${appname}.desktop"
  install -D -m 644 "init/systemd/${appname}.service" "${pkgdir}/usr/lib/systemd/system/${appname}.service"
  echo "u ${appname} - \"${appname} daemon\"" > "${appname}.sysusers"
  install -D -m 644 "${appname}.sysusers" "${pkgdir}/usr/lib/sysusers.d/${appname}.conf"
  install -D -m 644 "init/systemd/${appname}.tmpfiles" "${pkgdir}/usr/lib/tmpfiles.d/${appname}.conf"
}
