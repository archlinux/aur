# Maintainer: ianLe1 <322751303+ianLe1@users.noreply.github.com>
pkgname=quark-drive-lite-bin
_pkgname=QuarkDriveLite
pkgver=1.3.7
pkgrel=1
pkgdesc="轻巧、纯粹、高速的夸克网盘桌面客户端（官方预编译发行版）"
arch=('x86_64')
url='https://github.com/xiaodianshiuwu/quark-drive-lite'
license=('AGPL-3.0-only AND LicenseRef-Quark-Drive-Lite-Official-Release-EULA')
depends=('webkit2gtk-4.1' 'gtk3')
optdepends=(
  'xdg-desktop-portal: 系统文件选择对话框'
  'xdg-desktop-portal-gtk: 文件选择对话框的 GTK 后端'
)
provides=('quark-drive-lite')
conflicts=('quark-drive-lite')
options=('!strip' '!debug')
source=(
  "quark-drive-lite_${pkgver}_amd64.deb::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-Linux-x64.deb"
  "LICENSE::${url}/raw/v${pkgver}/LICENSE"
  "LICENSING.md::${url}/raw/v${pkgver}/LICENSING.md"
  "OFFICIAL_RELEASE_EULA.md::${url}/raw/v${pkgver}/docs/OFFICIAL_RELEASE_EULA.md"
)
sha256sums=(
  '42bff58e725457ca48a2651cd3226d60768b715705334baea064b6731065dbac'
  '0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0'
  'bee38ad26bb860da7eb5b61f0044adde27fbf0663ac64917d62a70854240862e'
  '5b99ce063f97b6c72b796676fd711764fde84608e7484bb16664693e257b6b0d'
)

package() {
  ar p "$srcdir/quark-drive-lite_${pkgver}_amd64.deb" data.tar.gz | tar -xz -C "$pkgdir"

  ln -s quark-drive-lite-tauri "$pkgdir/usr/bin/quark-drive-lite"

  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/LICENSING.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSING.md"
  install -Dm644 "$srcdir/OFFICIAL_RELEASE_EULA.md" "$pkgdir/usr/share/licenses/$pkgname/OFFICIAL_RELEASE_EULA.md"
}
