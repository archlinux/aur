# Maintainer: Scrimas
# A bot publishes each new full release here within about 2 hours. Pre-releases: mhgurecomp-prerelease-bin.
pkgname=mhgurecomp-bin
pkgver=0.22.1
pkgrel=1
pkgdesc='Native PC port of Monster Hunter Generations Ultimate (needs your own 1.4.0 game files)'
arch=('x86_64')
url='https://github.com/morerokk/MHGURecomp'
license=('MIT')
depends=('bash' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libstdc++' 'vulkan-icd-loader' 'zlib')
provides=('mhgurecomp')
conflicts=('mhgurecomp')
options=('!strip' '!debug')
source=("mhgurecomp-$pkgver.tar.gz::$url/releases/download/$pkgver/Linux-MHGURecomp.$pkgver.tar.gz"
        "mhgurecomp-$pkgver.png::https://raw.githubusercontent.com/morerokk/MHGURecomp/$pkgver/extras/icon/mhgurecomp-128.png"
        'mhgurecomp.sh'
        'mhgurecomp.desktop')
sha256sums=('2f77647f8d7006ef123591e42cfabd655093135d0c61866a8dbb153d3d7b999d'
            '1c9c8316f2e7a4de691d2fc2d4fe3e5d756c535686217bbbb764ee8e39a077cd'
            '31c925020bce9e704320bc86abbde5b9c60762ae8974c4deaf20994c40756f29'
            'f3d265394e31e23ded3733fc5995cc4394c6860792545363b11db2c4bfd239dd')

package() {
  cd Linux-MHGURecomp
  # The whole release folder, so files a later release adds come along. Left out: its updater (pacman updates
  # this package) and its empty data / mods / cheats folders (they are in the player's folder: mhgurecomp.sh).
  install -d "$pkgdir/opt/mhgurecomp" "$pkgdir/usr/share/licenses/$pkgname"
  cp -r --no-preserve=ownership . "$pkgdir/opt/mhgurecomp/"
  rm -rf "$pkgdir/opt/mhgurecomp/"{mhgurecomp-updater,data,mods,cheats,licenses}
  cp -r --no-preserve=ownership licenses/. "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm755 "$srcdir/mhgurecomp.sh" "$pkgdir/usr/bin/mhgurecomp"
  install -Dm644 "$srcdir/mhgurecomp.desktop" -t "$pkgdir/usr/share/applications"
  install -Dm644 "$srcdir/mhgurecomp-$pkgver.png" "$pkgdir/usr/share/icons/hicolor/128x128/apps/mhgurecomp.png"
}
