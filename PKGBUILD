# Maintainer: coxackie <kostas.kardaras@gmail.com>

pkgname=systemd-oomd-defaults-cachyos
pkgver=1.4.9
pkgrel=1
pkgdesc="CachyOS configuration files for systemd-oomd"
arch=('any')
url="https://github.com/CachyOS/CachyOS-Settings"
license=('GPL-2.0-or-later')
depends=('systemd' 'bash' 'coreutils')
provides=('systemd-oomd-defaults')
conflicts=('systemd-oomd-defaults' 'cachyos-settings')

_source="https://raw.githubusercontent.com/CachyOS/CachyOS-Settings/refs/tags/${pkgver}/usr/lib/systemd"
_prefix="${pkgname}-${pkgver}"
_system="system/system.slice.d/10-oomd-per-slice-defaults.conf"
_session="user/session.slice.d/10-ignore-session-slice.conf"
_generator="user-generators/cachyos-oomd-generator"

source=("${_prefix}-system.conf::${_source}/${_system}"
        "${_prefix}-session.conf::${_source}/${_session}"
        "${_prefix}-generator::${_source}/${_generator}")
sha256sums=('4a428558b1936b01eeed5714ce1886d8febf7557c669d451558316e65abe8f6b'
            '806e6963480166682b812ba36692c8741864cb1aa36a18144330e77f06707115'
            '3d9d4d5090634bed44486e1d0099258dad7bbf3bc3643c4f719129cd66b6e091')

package() {
  local dest="$pkgdir/usr/lib/systemd"

  install -Dm0644 "${_prefix}-system.conf" "$dest/$_system"
  install -Dm0644 "${_prefix}-session.conf" "$dest/$_session"
  install -Dm0755 "${_prefix}-generator" "$dest/$_generator"
}
