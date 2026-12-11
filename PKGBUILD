# Maintainer: Sebastian Korotkiewicz <skorotkiewicz@gmail.com>
pkgname=romacs-bin
pkgver=0.1.2
pkgrel=3
pkgdesc='Extensible text editor (prebuilt binary)'
arch=('x86_64')
url='https://github.com/romacs-org/romacs'
license=('GPL-3.0-only')
depends=('fontconfig' 'freetype2' 'gcc-libs' 'glibc')
options=(!strip !debug)

_release="$url/releases/download/v$pkgver"
_source="$url/archive/refs/tags/v$pkgver.tar.gz"
source=("romacs-$pkgver-linux-x86_64.tar.gz::$_release/romacs-x86_64-linux.tar.gz"
        "romacs-$pkgver-source.tar.gz::$_source"
        "romacs.sh")
sha256sums=('fb433bc19a756292087f8aa3128b15840d9ba0fd87a3d60d1cafe481323da202'
            'c979b310646f6b6cc799bf70cee6448bb3ef5c1712e2989546d6d752a7e479c0'
            'ceb74df3be332f0c6f2f5b5ca96cbc476c70603c45a8b8b64091ab90db0ec5b7')

package() {
  cd "$srcdir/romacs-x86_64-linux"

  install -Dm755 "$srcdir/romacs.sh" "$pkgdir/usr/bin/romacs"
  install -Dm755 bin/romacs-agent-host "$pkgdir/usr/bin/romacs-agent-host"

  # Extract lisp directory from source tarball
  tar -xzf "$srcdir/romacs-$pkgver-source.tar.gz" -C "$srcdir" "romacs-$pkgver/lisp"
  install -dm755 "$pkgdir/usr/share/romacs"
  cp -a "$srcdir/romacs-$pkgver/lisp" "$pkgdir/usr/share/romacs/lisp"
  install -Dm755 bin/romacs-browser "$pkgdir/usr/bin/romacs-browser"
  install -Dm755 bin/romacs-keeper "$pkgdir/usr/bin/romacs-keeper"
  install -Dm755 bin/romacs-mail "$pkgdir/usr/bin/romacs-mail"
  install -Dm755 bin/romacs-mcp "$pkgdir/usr/bin/romacs-mcp"
  install -Dm755 bin/romacs-remote "$pkgdir/usr/bin/romacs-remote"
  install -Dm755 bin/romacs-vm-gui "$pkgdir/usr/bin/romacs-vm-gui"

  install -Dm644 share/applications/romacs.desktop "$pkgdir/usr/share/applications/romacs.desktop"
  install -Dm644 share/icons/hicolor/scalable/apps/romacs.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/romacs.svg"

  install -dm755 "$pkgdir/usr/share/romacs"
  cp -a share/romacs/assets "$pkgdir/usr/share/romacs/"
  cp -a share/romacs/etc "$pkgdir/usr/share/romacs/"

  install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING"
  install -Dm644 share/romacs/etc/COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING.etc"
}
