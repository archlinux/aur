# Maintainer: Srinivasan Rangarajan <srinivasanr at gmail dot com>
pkgname=raea-bin
_pkgname=raea
pkgver=0.3.2
pkgrel=1
pkgdesc="Render Anything Engine: videos, motion graphics, 3D and games as React and TypeScript, rendered on your GPU"
arch=('x86_64')
url="https://raea.io"
license=('FSL-1.1-ALv2')
depends=(
  'gcc-libs'
  'glibc'
  'alsa-lib'
  'fontconfig'
  'ffmpeg'
  'systemd-libs'
  'vulkan-icd-loader'
  'libxkbcommon-x11'
  'libx11'
  'libxcursor'
  'libxi'
  'libxrandr'
)
optdepends=(
  'vulkan-driver: GPU rendering (mesa provides llvmpipe as a fallback)'
  'noto-fonts-cjk: Japanese, Chinese and Korean text'
  'xorg-server-xvfb: headless app checks on a server'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
install=$pkgname.install
source=("$_pkgname-$pkgver-linux-x86_64.tar.gz::https://github.com/shinyobjectz/raea/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/shinyobjectz/raea/v$pkgver/LICENSE")
sha256sums=('07b111971ae84d7d84d582ee4151ce9af5fd464a2b5a16fca110f71d67d8ab10'
            'fe3ce8198545420f93b83a2fd02e6fff4a4414ffcb2309df50878adf39d1c392')

package() {
  # raea finds its share/ relative to its own executable, so keep the release layout intact under /opt
  install -d "$pkgdir/opt/$_pkgname"
  cp -a "$srcdir/$_pkgname/bin" "$srcdir/$_pkgname/share" "$pkgdir/opt/$_pkgname/"
  install -Dm644 "$srcdir/$_pkgname/README.txt" "$pkgdir/usr/share/doc/$_pkgname/README.txt"

  install -d "$pkgdir/usr/bin"
  local b
  for b in raea raea-page-host raea-rune-host raea-perceive; do
    ln -s "/opt/$_pkgname/bin/$b" "$pkgdir/usr/bin/$b"
  done

  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
