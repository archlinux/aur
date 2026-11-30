# Maintainer: yjun <jerrysteve1101 at gmail dot com>
# Maintainer: witt <1989161762 at qq dot com>

pkgname=todesk-bin
_pkgname=${pkgname%-bin}
_binaryname=ToDesk
pkgver=5.2.4.0
pkgrel=1
pkgdesc="Remote control and team work"
arch=('x86_64' 'aarch64')
url="https://www.todesk.com/"
license=('LicenseRef-proprietary')
depends=('gtk3'
         'libappindicator-gtk3'
         'noto-fonts-cjk'
         # ToDesk 与 libzrtc.so 直接 NEEDED nss / libpulse，包内未提供兜底
         'nss'
         'libpulse')
makedepends=('wget' 'tar')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
# !strip: strip could generate error.
# ---> 
# strip: error: the input file './opt/todesk/bin/todesk' has no sections
# strip: error: the input file './opt/todesk/bin/todeskd' has no sections
#
# emptydirs: leave /opt/todesk/config empty dir
options=('!strip' 'emptydirs')
DLAGENTS=("https::/usr/bin/wget -U 'Mozilla' -O %o %u")
install="${_pkgname}.install"
source=('license.html')
source_x86_64=("https://dl.todesk.com/linux/${_pkgname}-v${pkgver}-amd64.deb")
source_aarch64=("https://dl.todesk.com/linux/${_pkgname}-v${pkgver}-arm64.deb")
# 不提供 armv7h：上游 armv7l 只有 2022-10-09 的 4.1.0 一个版本
# （todesk_4.1.0_armv7l.deb，注意是下划线命名，与 amd64/arm64 的 todesk-v<ver>-<arch>.deb 不同），
# 该包早已无法使用，更新版本一律 404，故 arch 中不含 armv7h
sha256sums=('402b2db2586c723af990beb0f96249b9680880f4f30e58a7cbe7cbd20b979a0b')
sha256sums_x86_64=('c25419999601837b788dc9d8ce113e09633913abc9a7d707b5ce4fbb347bb2ff')
sha256sums_aarch64=('e74139e4cf5034461357d6de6de201448e24b66fe4e3a733f297e2038ce79862')

_install() {
  find ${@: 2} -type f -exec install -Dm$1 {} ${pkgdir}/{} \;
}

build() {
  mkdir -p "${srcdir}/build"

  # 4.9.7.0 起上游把 data.tar.zst 换成了 data.tar.xz，这里不再写死压缩格式
  local _data
  for _data in "${srcdir}"/data.tar.*; do
    tar -xf "${_data}" -C "${srcdir}/build"
  done
}

package() {
  cd ${srcdir}/build/

  # binary wrapper
  install -Dm755 usr/local/bin/${_pkgname} -t ${pkgdir}/usr/bin/

  # binary & scripts
  install -Dm755 opt/${_pkgname}/bin/${_binaryname}{,_Service,_Session} -t ${pkgdir}/opt/${_pkgname}/bin
  install -Dm755 opt/${_pkgname}/bin/CrashReport -t ${pkgdir}/opt/${_pkgname}/bin

  # lib
  # bundled libaray for hardware video encode
  cp -a opt/${_pkgname}/bin/*.so* ${pkgdir}/opt/${_pkgname}/bin/
  # _install 644 opt/${_pkgname}/bin -name libzrtc.so

  # 上游新增 opt/todesk/lib：系统缺失时提供 xcb / pipewire 兜底库，
  # 由 todesk.install 在 post_install 里按需软链到 bin/（RPATH=$ORIGIN）
  # （x86_64 自 4.9.8.1、aarch64 自 5.2.4.0 起提供）
  cp -a opt/${_pkgname}/lib ${pkgdir}/opt/${_pkgname}/

  # icon
  # find opt/${_pkgname}/res -maxdepth 1 -type f -exec install -Dm644 {} ${pkgdir}/{} \;
  _install 644 opt/${_pkgname}/res -maxdepth 1

  # config 
  # empty dir
  install -dm755 ${pkgdir}/opt/${_pkgname}/config

  # desktop entry 
  install -Dm644 usr/share/applications/${_pkgname}.desktop -t ${pkgdir}/usr/share/applications

  # systemd service
  install -Dm644 etc/systemd/system/${_pkgname}d.service -t ${pkgdir}/usr/lib/systemd/system 

  # icon
  # find usr/share/icons -type f -exec install -Dm644 {} ${pkgdir}/{} \;
  _install 644 usr/share/icons

  # license
  install -Dm644 ${srcdir}/license.html -t ${pkgdir}/usr/share/licenses/${pkgname}/
}
# vim: set sw=2 ts=2 et:
