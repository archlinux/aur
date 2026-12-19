# Maintainer: Vitaliy VVS Star <vitaliy <dot> star <at> Gmail-DOT-Com>
# Contributor: NVIDIA AutoFA <https://github.com/NVIDIA/AutoFA>
pkgname=autofa
pkgver=0.1.0
pkgrel=1
pkgdesc='NVIDIA toolkit for automated failure analysis of AI model and agent harness evaluation traces'
arch=(x86_64)
url='https://github.com/NVIDIA/AutoFA'
license=(Apache-2.0 CC-BY-4.0)
depends=(python)
optdepends=(
  'libreoffice: Office document artifact rendering'
  'ffmpeg: audio and video artifact inspection'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/NVIDIA/AutoFA/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2b8ab0c92155c5eacdb2204fd695fe504d91d21a2ac7f19cbf6967055f09bfcb')

# shortcut: deps are pulled from PyPI into a self-contained /opt venv (claude-agent-sdk etc. are not in Arch repos), upgrade to split python-* packages when they land
build() {
  cd AutoFA-$pkgver
  python -m venv "$srcdir/venv"
  "$srcdir/venv/bin/pip" install .
}

package() {
  install -d "$pkgdir/opt"
  cp -a "$srcdir/venv" "$pkgdir/opt/$pkgname"
  # venv was built under $srcdir; repoint relocated venv scripts at their final location
  find "$pkgdir/opt/$pkgname/bin" -maxdepth 1 -type f -exec sed -i '1s|^#!.*/bin/python|#!/opt/autofa/bin/python|' {} +
  rm -rf "$pkgdir/opt/$pkgname/include"
  install -d "$pkgdir/usr/bin"
  ln -s "/opt/$pkgname/bin/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 AutoFA-$pkgver/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 AutoFA-$pkgver/NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -Dm644 AutoFA-$pkgver/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
