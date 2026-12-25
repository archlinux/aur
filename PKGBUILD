# Maintainer: so5iso4ka <so5iso4ka@icloud.com>
# Contributor: MiguVT <contacto@miguvt.com>
pkgname=freesmlauncher-bin
pkgver=3.1.0
pkgrel=1
pkgdesc="Minecraft launcher with offline accounts support (binary release)"
arch=(x86_64 aarch64)
url='https://freesmlauncher.org/'
license=('GPL-3.0-only AND LGPL-3.0-or-later AND LGPL-2.0-or-later AND Apache-2.0 AND MIT AND LicenseRef-Batch AND OFL-1.1')
depends=(
  glibc
  hicolor-icon-theme
  java-runtime
  libgcc
  libglvnd
  libstdc++
  pciutils
  'qt6-base>=6.11'
  qt6-imageformats
  qt6-networkauth
  qt6-svg
)
provides=(freesmlauncher)
conflicts=(freesmlauncher)
options=(!debug)
optdepends=(
  'glfw-pure: Native Wayland support'
  'openal: to use system OpenAL libraries'
  'visualvm: Profiling support'
  'xorg-xrandr: for older minecraft versions'
  'flite: minecraft voice narration'
  'sdl3: to use system SDL libraries'
)

source=("FreesmLauncher-${pkgver}-COPYING.md::https://raw.githubusercontent.com/FreesmTeam/FreesmLauncher/${pkgver}/docs/COPYING.md")
source_x86_64=("https://github.com/FreesmTeam/FreesmLauncher/releases/download/${pkgver}/FreesmLauncher-Linux-Qt6-${pkgver}.tar.gz")
source_aarch64=("https://github.com/FreesmTeam/FreesmLauncher/releases/download/${pkgver}/FreesmLauncher-Linux-aarch64-Qt6-${pkgver}.tar.gz")
sha256sums=('60469753a54e45a3e0802b7bc32679b9a71bb897c4920a7a96cfe92b97092cd5')
sha256sums_x86_64=('9b7c9383c463c68db09601c502d4c2a4bfb83f8a8834f4cfe74e609d0ea34096')
sha256sums_aarch64=('c25a41e8866cb398dbf5059fd836486269655f8217986066dd21c3b6e3cea153')

package() {
  cd "freesmlauncher-${pkgver}"

  install -Dm755 bin/freesmlauncher -t "$pkgdir/usr/bin"
  cp -r --preserve=mode share "$pkgdir/usr/"
  install -Dm644 "$srcdir/FreesmLauncher-${pkgver}-COPYING.md" \
    "$pkgdir/usr/share/licenses/$pkgname/COPYING.md"
}

# vim:set ts=2 sw=2 et:
