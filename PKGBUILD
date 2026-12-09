# Maintainer: Takahashi Rinta <1586182829@qq.com>
# 预编译包：二进制取自 GitHub Release 资产（同 v0.2.0 的 crates.io 源码提交）。
# 运行时资源（语言包 / VERSION）由 `kanesumi-runtime` 提供，本包只装程序本体与桌面条目。
pkgname=kanesumi-gallery-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Kanesumi Gallery: control gallery for the Kanesumi design language (prebuilt)'
arch=('x86_64')
url='https://github.com/ProjectArcturius/Kanesumi'
license=('Apache-2.0')
depends=(
  'kanesumi-runtime'
  'wayland'
  'libxkbcommon'
  'libdrm'
  'mesa'
  'expat'
  'libffi'
  'noto-fonts'
  'noto-fonts-cjk'
)
optdepends=(
  'xdg-desktop-portal: file chooser, open URI and appearance settings'
  'xdg-desktop-portal-gtk: generic backend when the desktop does not ship one'
)
provides=('kanesumi-gallery')
conflicts=('kanesumi-gallery')
source=("$pkgname-$pkgver.tar.gz::https://github.com/ProjectArcturius/Kanesumi/releases/download/v$pkgver/kanesumi-gallery-$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('84278f720965f02475fb95f165d4846a37560772a3519bc097448b0406486038')

package() {
  local src="kanesumi-gallery-$pkgver"
  install -Dm755 "$src/bin/kanesumi-gallery" "$pkgdir/usr/bin/kanesumi-gallery"
  install -Dm644 "$src/share/applications/org.ether.gallery.desktop" \
    "$pkgdir/usr/share/applications/org.ether.gallery.desktop"
  install -Dm644 "$src/share/icons/hicolor/scalable/apps/org.ether.gallery.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/org.ether.gallery.svg"
  install -Dm644 "$src/share/licenses/kanesumi/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$src/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
