# Maintainer: Patrick Lorio <patrick@playit.gg>
# Contributor: Gilwiljam <gillbilljam@gmail.com>
# Contributor: Samuel Corsi-House <chouse.samuel@gmail.com>

pkgname=playit-bin
pkgver=2.1.0
pkgrel=1
pkgdesc='Tool to make your locally running game server public (Binary Version)'
arch=('x86_64' 'aarch64' 'armv7h' 'i686')
url='https://playit.gg'
license=('BSD-2-Clause')
depends=('logrotate')
provides=("playit=${pkgver}")
conflicts=('playit' 'playit-debug')
install="${pkgname}.install"

_repo='playit-cloud/playit-agent'
_release_base="https://builds.playit.gg/${pkgver}"
_raw_base="https://raw.githubusercontent.com/${_repo}/v${pkgver}"

source=(
  "playit-${pkgver}::${_raw_base}/linux/playit"
  "logrotate.conf-${pkgver}::${_raw_base}/linux/logrotate.conf"
  "playit.service-${pkgver}::${_raw_base}/linux/playit.service"
  "playit.openrc-${pkgver}::${_raw_base}/linux/playit.openrc"
  "playit.sysusers-${pkgver}::${_raw_base}/linux/playit.sysusers"
  "LICENSE.txt-${pkgver}::${_raw_base}/LICENSE.txt"
)
source_x86_64=(
  "playit-cli-linux-amd64-${pkgver}::${_release_base}/playit-cli-linux-amd64"
  "playit-linux-amd64-${pkgver}::${_release_base}/playit-linux-amd64"
)
source_aarch64=(
  "playit-cli-linux-aarch64-${pkgver}::${_release_base}/playit-cli-linux-aarch64"
  "playit-linux-aarch64-${pkgver}::${_release_base}/playit-linux-aarch64"
)
source_armv7h=(
  "playit-cli-linux-armv7-${pkgver}::${_release_base}/playit-cli-linux-armv7"
  "playit-linux-armv7-${pkgver}::${_release_base}/playit-linux-armv7"
)
source_i686=(
  "playit-cli-linux-i686-${pkgver}::${_release_base}/playit-cli-linux-i686"
  "playit-linux-i686-${pkgver}::${_release_base}/playit-linux-i686"
)

sha256sums=('daa9b021f23bddaa04c29532088ab3f1967591bba11ed98eb8ced4d53e67858d'
            '0e22e81c51c31325dd2acff4ec7399ceede0e83384547457ef64ec52fa72cdd1'
            '2a3c0dd7bd405d1e50be123534c87224e9da66aecbfe8a2ef596600a8624f773'
            'eff35e0735583ab5c1043fc62823d25d217981510fe4e6cb91c99d13e583bfad'
            'a07e7ae69701e99224bfcd8a464b028c7e7eef241017900701b70ac903e42d39'
            'f9d32c6b4a6055b2bfa48543d68119efc46ea4606f0d9cc973cb273dcd59be9c')
sha256sums_x86_64=('364c365900fbc207b85846e9d7534d0a747a0f70b22c5d967f3b001f2c14363e'
                   '86f36c295f281b575269c216d58268c4ebdb7efa7fe9d012542295cc7d043e24')
sha256sums_aarch64=('54d5e3bbbf98f4ebdf29b317f45d45e10c3775eaf0418ea75b01fb4fda6477f5'
                    'b72725a627685e0064ba3c5ccf3ac5ba45278620e3fc1bba1bb5d9f8ec40a538')
sha256sums_armv7h=('c2793928296a15940ed02c97cf5d4488ca2d7b32a7450e85f1e99e4f6f613ec7'
                   '98b98cee830fba093e19b67678d8056e1d53b3f0159ce9cf221942772e7ab127')
sha256sums_i686=('8f25b12618c889ac185512bfa03d4f0465ab5aa89c3fdb2d6d39ff480f3d14ea'
                 '6a99493b10a3b7bfecbf2a9389361a0b38fd11a8e1d0cc530b7123abaf6430c8')

package() {
  local cli_bin
  local daemon_bin

  case "${CARCH}" in
    x86_64)
      cli_bin='playit-cli-linux-amd64'
      daemon_bin='playit-linux-amd64'
      ;;
    aarch64)
      cli_bin='playit-cli-linux-aarch64'
      daemon_bin='playit-linux-aarch64'
      ;;
    armv7h)
      cli_bin='playit-cli-linux-armv7'
      daemon_bin='playit-linux-armv7'
      ;;
    i686)
      cli_bin='playit-cli-linux-i686'
      daemon_bin='playit-linux-i686'
      ;;
    *)
      printf 'Unsupported architecture: %s\n' "${CARCH}" >&2
      return 1
      ;;
  esac

  install -Dm0755 "${srcdir}/${cli_bin}-${pkgver}" "${pkgdir}/opt/playit/agent"
  install -Dm0755 "${srcdir}/${daemon_bin}-${pkgver}" "${pkgdir}/opt/playit/playitd"
  install -Dm0755 "${srcdir}/playit-${pkgver}" "${pkgdir}/opt/playit/playit"

  install -Dm0644 "${srcdir}/logrotate.conf-${pkgver}" "${pkgdir}/etc/logrotate.d/playit"
  install -Dm0644 "${srcdir}/playit.service-${pkgver}" "${pkgdir}/usr/lib/systemd/system/playit.service"
  install -Dm0644 "${srcdir}/playit.service-${pkgver}" "${pkgdir}/opt/playit/share/init/systemd/playit.service"
  install -Dm0755 "${srcdir}/playit.openrc-${pkgver}" "${pkgdir}/opt/playit/share/init/openrc/playit"
  install -Dm0644 "${srcdir}/playit.sysusers-${pkgver}" "${pkgdir}/usr/lib/sysusers.d/playit.conf"
  install -Dm0644 "${srcdir}/LICENSE.txt-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"

  install -dm0750 "${pkgdir}/etc/playit"
  install -dm0755 "${pkgdir}/usr/bin"

  ln -s /opt/playit/playit "${pkgdir}/usr/bin/playit"
  ln -s /opt/playit/playitd "${pkgdir}/usr/bin/playitd"
}
