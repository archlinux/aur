# Maintainer: nlsdt <nlsdt@nlsdt.cc>
# SPDX-License-Identifier: 0BSD

pkgname=pilinara-bin
_pkgname=pilinara
pkgver=2.2.2
pkgrel=1
url="https://github.com/Starfallan/PiliNara"
pkgdesc="PiliPlus 的第三方Fork版本，做了一些自用改动"
arch=('x86_64')
license=('GPL-3.0-or-later')
depends=('gtk3' 'mpv' 'libayatana-appindicator' 'webkit2gtk-4.1')
provides=('pilinara')
conflicts=('pilinara' 'pilinara-git')
options=('!debug' '!strip')

source_x86_64=("https://github.com/Starfallan/PiliNara/releases/download/2.2.2/PiliNara_linux_2.2.2%2B6344_amd64.tar.gz"
               "com.example.pilinara-${pkgver}.desktop::https://raw.githubusercontent.com/Starfallan/PiliNara/${pkgver}/assets/linux/com.example.pilinara.desktop")
sha256sums_x86_64=('4d6c2a7c51ce9ec4f3c65aa65cc9b491ea36be9318b36505c4f13eb75e6da03c'
                   '9e9bc02c0796ce84808becf9095aa709993798f7f1bce51d77e2830101925ac5')

package() {
  # 建立目录
  install -d "$pkgdir/opt/$_pkgname"
  install -d "$pkgdir/usr/bin"
  # 安装文件
  install -Dm755 "$srcdir/$_pkgname" "$pkgdir/opt/$_pkgname/$_pkgname"
  cp -a "$srcdir/lib" "$pkgdir/opt/$_pkgname/"
  cp -a "$srcdir/data" "$pkgdir/opt/$_pkgname/"
  # 安装图标
  install -Dm644 "$srcdir/data/flutter_assets/assets/images/logo/logo.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"
  # 安装 .desktop
  install -Dm644 "$srcdir/com.example.$_pkgname-${pkgver}.desktop" \
    "$pkgdir/usr/share/applications/com.example.$_pkgname.desktop"
  # 链接主程序
  ln -s "/opt/$_pkgname/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
}
