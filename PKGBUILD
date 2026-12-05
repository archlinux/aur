# Maintainer: n0yd <deehark87 at gmail dot com>
pkgname=re-amped2
pkgver=0.6.3
pkgrel=1
pkgdesc='Installer for RE-Amped2, a native PC port of Amped 2'
arch=('x86_64')
url='https://github.com/Nico-D-eu/RE-Amped2'
license=('MIT' 'LGPL-2.1-or-later')
depends=('bash' 'cmake' 'coreutils' 'gawk' 'gcc' 'glibc' 'libepoxy'
         'libglvnd' 'ninja' 'openssl' 'pkgconf' 'python' 'sdl2')
optdepends=(
  'java-runtime-headless: builds the RE-Amped2 menu mod'
  'ffmpeg: optional HD movie conversion and playback'
)
options=('!debug')
_archive="RE-Amped2-v${pkgver}-Linux-x64"
source=("${url}/releases/download/v${pkgver}/${_archive}.tar.gz")
sha256sums=('e05b8a7a749030af6dd2ef453dbacb76f372fe75565207e5d402cf784f0dd93c')

package() {
  # The Linux-x64 archive has no top-level directory.
  cd "$srcdir"
  local payload="$pkgdir/usr/lib/$pkgname"
  local licenses="$pkgdir/usr/share/licenses/$pkgname"

  install -d "$payload" "$licenses" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership amped2 xboxrecomp tools "$payload/"
  install -m755 install.sh "$payload/install.sh"
  install -m644 INSTALL.txt manifest.txt RE-Amped2.png "$payload/"
  install -m644 amped2/LICENSE "$licenses/RE-Amped2-LICENSE"
  install -m644 xboxrecomp/LICENSE "$licenses/xboxrecomp-LICENSE"
  install -m644 amped2/licenses/*-LICENSE.txt xboxrecomp/LICENSES/LGPL-2.1.txt "$licenses/"

  ln -s "../lib/$pkgname/install.sh" "$pkgdir/usr/bin/re-amped2-setup"
}
