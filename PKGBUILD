# Maintainer: Hai Zhang <dreaming.in.code.zh@gmail.com>

# Finding dependencies:
# (export LANG=C && comm -23 <(find /opt/android-sdk/emulator/ -type f -executable | xargs readelf -d 2>/dev/null | grep -oP '(?<=Shared library: \[).*(?=\])' | sort | uniq) <(find /opt/android-sdk/emulator/ -type f -name '*.so*' -printf '%f\n' | sort | uniq) | (cd /lib/ && xargs pacman -Qo) | cut -d' ' -f5 | sort | uniq)

pkgname=android-emulator
pkgver=37.3.10
pkgrel=2
pkgdesc='Google Android Emulator'
arch=('x86_64')
url='https://developer.android.com/studio/releases/emulator.html'
license=('custom')
depends=('dbus' 'expat' 'glibc' 'libbsd' 'libdrm' 'libgcc' 'libice' 'libpng'
         'libpulse' 'libsm' 'libtiff' 'libx11' 'libxcb' 'libxext' 'libxi'
         'libxkbfile' 'nspr' 'nss' 'util-linux-libs' 'zlib')
options=('!strip' '!debug')
install="${pkgname}.install"
source=('https://dl.google.com/android/repository/emulator-linux_x64-16970787.zip'
        "${pkgname}.sh"
        "${pkgname}.csh"
        'package.xml')
sha1sums=('5f7314368fc6c05c937f6991bb4106214dc389e7'
          '7e6d0b8932c816d26aa21aa5b44fc361a96c0d5a'
          'e1485ef14463f275005cae43a0a1e43ce52354ca'
          '896fe045283f91be82d668d7163ee7b32451f4f5')

package() {
  install -Dm755 "${pkgname}.sh" "${pkgdir}/etc/profile.d/${pkgname}.sh"
  install -Dm755 "${pkgname}.csh" "${pkgdir}/etc/profile.d/${pkgname}.csh"

  install -d "${pkgdir}/opt/android-sdk/"
  cp -a emulator "${pkgdir}/opt/android-sdk/"
  install -Dm755 'package.xml' "${pkgdir}/opt/android-sdk/emulator/package.xml"

  # Fix broken permissions
  chmod -R o=g "${pkgdir}/opt/android-sdk/emulator"
  find "${pkgdir}/opt/android-sdk/emulator" -perm 744 -exec chmod 755 {} +
}

# getver: https://developer.android.com/studio/releases/emulator.html
# see https://dl.google.com/android/repository/repository2-1.xml for new versions
# vim:set ts=2 sw=2 et:
