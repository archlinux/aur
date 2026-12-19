# Maintainer: gimgiwer <gimgiwer@gmail.com>
pkgname=codex-desktop-patcher-bin
pkgver=2026.12.19
pkgrel=2
pkgdesc='ASAR patcher for Linux Codex Desktop (Fast mode and codex-lb dictation)'
arch=('any')
url='https://github.com/gimgiwer/codex-desktop-patcher'
license=('GPL-3.0-or-later')
provides=('codex-desktop-patcher')
conflicts=('codex-desktop-patcher' 'codex-desktop-patcher-git')
optdepends=('chatgpt-desktop: target Codex Desktop installation')
install="$pkgname.install"
source=(
  "$pkgname-$pkgver::$url/releases/download/v$pkgver/codex-desktop-patcher-linux-x86_64"
  "95-codex-desktop-patcher.hook::$url/raw/v$pkgver/hooks/95-codex-desktop-patcher.hook"
  "LICENSE::$url/raw/v$pkgver/LICENSE"
)
sha256sums=(
  '36e07da2fe2dba441537523005841ddd8db2cc4fa65177e3f3885e1e7078aee6'
  '05ee0486a81778aebaedb28802b745e685566777ca2f3506af77e612a3746b48'
  'fb981668c18a279e285fc4d83fba1e836cc84dd4daa73c9697d3cfd2d8aca6e0'
)

package() {
  install -Dm 0755 "$srcdir/$pkgname-$pkgver" "$pkgdir/usr/bin/codex-desktop-patcher"
  install -Dm 0644 "$srcdir/95-codex-desktop-patcher.hook" \
    "$pkgdir/usr/share/libalpm/hooks/95-codex-desktop-patcher.hook"
  sed -i 's|^Exec = /usr/local/bin/codex-desktop-patcher|Exec = /usr/bin/codex-desktop-patcher|' \
    "$pkgdir/usr/share/libalpm/hooks/95-codex-desktop-patcher.hook"
  install -Dm 0644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
