# Maintainer: David Newhall II <captain at golift dot io>
# Maintainer: Donald Webster <fryfrog at gmail dot com>

pkgname='notifiarr-bin'
appname='notifiarr'
pkgver=0.12.0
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
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Notifiarr/notifiarr/archive/refs/tags/v0.12.0.tar.gz")
sha256sums=('5e68087d4431496f1cd2036231457051f7756002c48cebd8883a030e27b9e821')
source_x86_64=("${pkgname}-${pkgver}.x86_64.gz::https://github.com/Notifiarr/notifiarr/releases/download/v0.12.0/notifiarr.amd64.linux.gz")
source_armhf=("${pkgname}-${pkgver}.armhf.gz::https://github.com/Notifiarr/notifiarr/releases/download/v0.12.0/notifiarr.arm.linux.gz")
source_armv7h=("${pkgname}-${pkgver}.armv7h.gz::https://github.com/Notifiarr/notifiarr/releases/download/v0.12.0/notifiarr.arm.linux.gz")
source_aarch64=("${pkgname}-${pkgver}.aarch64.gz::https://github.com/Notifiarr/notifiarr/releases/download/v0.12.0/notifiarr.arm64.linux.gz")
source_i686=("${pkgname}-${pkgver}.i686.gz::https://github.com/Notifiarr/notifiarr/releases/download/v0.12.0/notifiarr.386.linux.gz")
source_pentium4=("${pkgname}-${pkgver}.pentium4.gz::https://github.com/Notifiarr/notifiarr/releases/download/v0.12.0/notifiarr.386.linux.gz")
sha256sums_x86_64=('ca7c813f877fd31c6545cbfff1db17a6130b3c68ea2c77deb7b63d978f3d3832')
sha256sums_armhf=('6e156c8e6288fc8aab6ef0cad8c49ad03735776843fe085e8d5fef5c2cebf46f')
sha256sums_armv7h=('6e156c8e6288fc8aab6ef0cad8c49ad03735776843fe085e8d5fef5c2cebf46f')
sha256sums_aarch64=('745073a3c3d5bf94d94d871c05a3baf028a060b082e951dc9ceec4b91f5282a1')
sha256sums_i686=('68f7c1e364a65e00ec6790f0fe31f7cf8120aea735ea14c99b0686cf70f866ed')
sha256sums_pentium4=('68f7c1e364a65e00ec6790f0fe31f7cf8120aea735ea14c99b0686cf70f866ed')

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
