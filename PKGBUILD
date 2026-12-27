# Maintainer: monsoon235 <29970829+monsoon235@users.noreply.github.com>
pkgname=macos-sequoia-sound-theme
pkgver=15.8.5
pkgrel=2
pkgdesc='macOS Sequoia sound theme for KDE Plasma and other freedesktop desktops (sounds extracted from Apple at build time)'
arch=('any')
url='https://support.apple.com/en-us/100100'
license=('LicenseRef-Apple')
# ocean is required, not optional: index.theme inherits it, and libcanberra drops the whole
# theme (silently falling back to freedesktop) if an inherited theme is not installed.
depends=('ocean-sound-theme')
makedepends=('python' 'ffmpeg')
optdepends=('libcanberra: playback (used by Plasma notifications)')
install="${pkgname}.install"
# The sounds themselves are range-read from Apple's OTA image in build(), because a
# source=() entry would mean downloading the whole 15 GB ZIP. Each file is pinned by
# SHA-256 in extract_sounds.py.
source=('extract_sounds.py' 'index.theme' 'NOTICE.txt')
sha256sums=('42296a6ece267b66ebeb2dbca6e24a1aec458d7e5705149a50e8a2a4fba21bf1'
            '6050fd9ded5f96c853c176bc424a11149122baef061ca9bead0e936b8e36f343'
            '62ba6d58d369d6951ce008a24b47a9c5e884862c85085bddd750422a5df14996')

build() {
  python -B "$srcdir/extract_sounds.py" "$srcdir/originals" "$srcdir/stage"
}

package() {
  local theme="$pkgdir/usr/share/sounds/macos-sequoia"
  install -d "$theme/stereo" "$theme/alerts"
  install -m644 "$srcdir/index.theme" "$theme/index.theme"
  cp -a --no-preserve=ownership "$srcdir"/stage/stereo/. "$theme/stereo/"
  cp -a --no-preserve=ownership "$srcdir"/stage/alerts/. "$theme/alerts/"
  chmod -R u=rwX,go=rX "$theme"
  install -Dm644 "$srcdir/NOTICE.txt" "$pkgdir/usr/share/licenses/$pkgname/NOTICE.txt"
}
