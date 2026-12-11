# Maintainer: Scrimas
# The newest MHGURecomp build, pre-releases included; a bot publishes each one here within about 2 hours. Installs
# beside mhgurecomp-bin (own program folder, command and menu entry) and shares its player folder.
pkgname=mhgurecomp-prerelease-bin
pkgver=0.22.1
pkgrel=1
pkgdesc='Native PC port of Monster Hunter Generations Ultimate, newest build including pre-releases (needs your own 1.4.0 game files)'
arch=('x86_64')
url='https://github.com/morerokk/MHGURecomp'
license=('MIT')
depends=('bash' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libstdc++' 'vulkan-icd-loader' 'zlib')
options=('!strip' '!debug')
source=("mhgurecomp-$pkgver.tar.gz::$url/releases/download/$pkgver/Linux-MHGURecomp.$pkgver.tar.gz"
        "mhgurecomp-$pkgver.png::https://raw.githubusercontent.com/morerokk/MHGURecomp/$pkgver/extras/icon/mhgurecomp-128.png"
        'mhgurecomp-prerelease.sh'
        'mhgurecomp-prerelease.desktop')
sha256sums=('2f77647f8d7006ef123591e42cfabd655093135d0c61866a8dbb153d3d7b999d'
            '1c9c8316f2e7a4de691d2fc2d4fe3e5d756c535686217bbbb764ee8e39a077cd'
            '803c999b72cca0be3b277aee8fd533665199a8f220f8df7cd1d78aa2bb296259'
            'e7d6f2ab17397eefbc3a73b7b7e96dc43bde305a8ab2bdc32fd1f2910180c328')

package() {
  cd Linux-MHGURecomp
  # As mhgurecomp-bin's package(), under -prerelease names so both can be installed: the whole release folder minus
  # its updater (pacman updates this package) and its empty data / mods / cheats folders (in the player's folder)
  install -d "$pkgdir/opt/mhgurecomp-prerelease" "$pkgdir/usr/share/licenses/$pkgname"
  cp -r --no-preserve=ownership . "$pkgdir/opt/mhgurecomp-prerelease/"
  rm -rf "$pkgdir/opt/mhgurecomp-prerelease/"{mhgurecomp-updater,data,mods,cheats,licenses}
  cp -r --no-preserve=ownership licenses/. "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm755 "$srcdir/mhgurecomp-prerelease.sh" "$pkgdir/usr/bin/mhgurecomp-prerelease"
  install -Dm644 "$srcdir/mhgurecomp-prerelease.desktop" -t "$pkgdir/usr/share/applications"
  install -Dm644 "$srcdir/mhgurecomp-$pkgver.png" "$pkgdir/usr/share/icons/hicolor/128x128/apps/mhgurecomp-prerelease.png"
}
