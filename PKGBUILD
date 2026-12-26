# Maintainer: detiam <dehe_tian at outlook dot com>
# Contributor: xiota
# Contributor: Michał Kopeć <michal (at) nozomi.space>
# Contributor: Tomasz Pakuła <tomasz.pakula.oficjalny (at) gmail.com>

## options
: "${_build_debug:=false}"

_pkgname="xone"
pkgname="xone-dkms-trigger-rumble-hack"
pkgver=0.6.1
pkgrel=1
pkgdesc='Modern Linux driver for Xbox One and Xbox Series X|S controllers (with trigger rumble hack)'
url="https://github.com/detiam/xone_trigger_rumble_hacks"
license=('GPL-2.0-or-later')
arch=('any')

depends=(
  'dkms'
  'xone-dongle-firmware'
)
makedepends=(
  'git'
)

provides=("$_pkgname-dkms")
conflicts=("$_pkgname-dkms")
_pkgsrc="dlundqvist.xone"
source=("$_pkgsrc::git+$url.git#commit=9d32f50691a72ac388dcf18e27e47e9b30befc31")
sha256sums=('d925410b72d3cac48e5a93870641a3c0090df61425e92a33515a66cccb8a782e')

package() {
  # set module version
  find "$_pkgsrc" -type f \( -name 'dkms.conf' -o -name '*.c' \) -exec sed -i "s/#VERSION#/$pkgver/" {} +

  if [[ "${_build_debug::1}" == "t" ]]; then
    echo 'ccflags-y += -DDEBUG' >> "$_pkgsrc/Kbuild"
  fi

  # copy module to /usr/src
  mkdir -pm755 "$pkgdir/usr/src/$_pkgname-$pkgver"
  cp -a "$_pkgsrc"/* "$pkgdir/usr/src/$_pkgname-$pkgver/"

  # blacklist xpad module
  install -Dm644 "$_pkgsrc/install/modprobe.conf" "$pkgdir/usr/lib/modprobe.d/$pkgname.conf"

  # enable trigger rumble hack default
  echo "options xone_gip_gamepad trigger_rumble_mode=3" >> "$pkgdir/usr/lib/modprobe.d/$pkgname.conf"
}
