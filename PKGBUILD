# Maintainer: fr0stb1rd <fr0stb1rd@proton.me>

_name=untrunc
pkgname=untrunc-bin
pkgver=2026.12.20
pkgrel=1
pkgdesc='Restores damaged (truncated) mp4, m4v, mov and 3gp videos, prebuilt with static FFmpeg'
arch=('x86_64' 'aarch64')
url='https://github.com/leylabuyuk/untrunc-linux-builds'
license=('GPL-2.0-or-later')
depends=('glibc' 'gcc-libs')
provides=("$_name")
conflicts=("$_name" 'untrunc-git' 'untrunc-anthwlock-git')
options=('!strip' '!debug')

# Automated upstream builds (FFmpeg statically linked); the version is the build date
_rel="https://github.com/leylabuyuk/untrunc-linux-builds/releases/download/${pkgver}"
source_x86_64=("${_name}-${pkgver}-linux-x86_64.tar.gz::${_rel}/${_name}-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${_name}-${pkgver}-linux-aarch64.tar.gz::${_rel}/${_name}-${pkgver}-linux-aarch64.tar.gz")

sha256sums_x86_64=('d4888166f62306f42e6404b8ad66b4b880af040c8fe7f3c36ac4ff833fc581b3')
sha256sums_aarch64=('d4cf3661c880e9767614d7eb01a27c9b9599dce3914e5cb8c5dd44c4f40bbf7c')

package() {
  local _dir="${_name}-${pkgver}-linux-${CARCH}"

  install -Dm755 "$srcdir/$_dir/untrunc" -t "$pkgdir/usr/bin/"
  install -Dm644 "$srcdir/$_dir/COPYING"   -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 "$srcdir/$_dir/README.md" -t "$pkgdir/usr/share/doc/$pkgname/"
}
