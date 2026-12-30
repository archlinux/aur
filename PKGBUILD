# Maintainer: BloodshedRomance
pkgname=rufina
pkgver=0.1.0
pkgrel=1
pkgdesc="Rufus-style bootable USB creator for Linux ISOs, disk images and Windows 10/11 installers"
arch=(any)
url="https://github.com/BloodshedRomance/rufina"
license=(GPL-3.0-or-later)
depends=(dosfstools hicolor-icon-theme pyside6 python python-jeepney udisks2)
optdepends=('exfatprogs: format sticks as exFAT'
            'ntfsprogs: format sticks as NTFS')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('246e66bf1435d6c5b61346aec9db6b410485355d900a548e9737aa3a5b7f8e71')

package() {
  cd "$pkgname-$pkgver"
  local site=$(python -c 'import site; print(site.getsitepackages()[0])')
  install -d "$pkgdir$site"
  cp -r src/rufina "$pkgdir$site/"
  find "$pkgdir" -name __pycache__ -prune -exec rm -r {} +
  python -m compileall -q -s "$pkgdir" "$pkgdir$site/rufina"
  printf '#!/bin/sh\nexec /usr/bin/python -I -m rufina "$@"\n' > rufina.sh
  install -Dm755 rufina.sh "$pkgdir/usr/bin/rufina"
  install -Dm644 src/rufina/rufina.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 src/rufina/rufina.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
