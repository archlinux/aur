pkgname=sfz-jrhodes3d
pkgver=20261122
pkgrel=1
pkgdesc="Jeff Learman's 1977 Rhodes Mark I Stage 73 electric piano for SFZ samplers"
arch=('any')
url='https://github.com/sfzinstruments/jlearman.jRhodes3d'
license=('CC-BY-4.0' 'CC0-1.0')
checkdepends=('flac')
optdepends=('sfizz-vst3: play in REAPER and other VST3 hosts'
            'sfizz-lv2: play in LV2 hosts'
            'sfizz-standalone: play without a plugin host')
_commit=4508215a0ec6613a2af19d6f4dc7b329e0e7bba0
source=("$pkgname-$pkgver.tar.gz::https://codeload.github.com/sfzinstruments/jlearman.jRhodes3d/tar.gz/$_commit")
sha256sums=('a830ef7d9e47cdc7e78dc5928828b7624a69767d6e0dcd9c3b7d3863cd9a3fb9')

# Verify the audio data in all three sample sets before packaging.
check() {
  cd "jlearman.jRhodes3d-$_commit"
  flac --silent --test jRhodes3d-{mono,st,sv}/*.flac
}

# Keep relative sample and include paths intact for portable SFZ playback.
package() {
  cd "jlearman.jRhodes3d-$_commit"
  local dest="$pkgdir/usr/share/sounds/sfz/jRhodes3d" bank
  install -Dm644 -t "$dest" *.sfz
  for bank in jRhodes3d-{mono,st,sv}; do
    install -Dm644 -t "$dest/$bank" "$bank"/*.{sfz,flac}
  done
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
