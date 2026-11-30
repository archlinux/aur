# Maintainer: TwilightMC OSS <https://github.com/BlackCatOfficialytb/TwilightMC-OSS>
pkgname=twilightmc-star-bin
pkgver=0.8.0~b1
pkgrel=1
pkgdesc="TwilightMC launcher (Star beta)"
arch=('x86_64')
url="https://github.com/BlackCatOfficialytb/TwilightMC-OSS"
license=('AGPL-3.0-or-later' 'Apache-2.0')
depends=('webkit2gtk-4.1' 'gtk3' 'openssl' 'alsa-lib' 'dbus')
provides=('twilightmc' 'twilightmc-bin')
conflicts=('twilightmc' 'twilightmc-bin')
options=('!strip' '!debug')
source=('twilight-v0.8.0b1-linux-gcc-x86_64.tar.zst::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/releases/download/v0.8.0b1/twilight-v0.8.0b1-linux-gcc-x86_64.tar.zst'
        'logo.png::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/blob/main/crates/twilight-ui/ui/public/logo.png?raw=true')
sha256sums=('8036117fef4a416dc7c88e5bcf7ed48cd0d052b9a986ec951fb811a3424c9379'
            'SKIP')

package() {
  cd "$srcdir" || return 1
  tar -xf 'twilight-v0.8.0b1-linux-gcc-x86_64.tar.zst'
  local bin
  bin="$(find "$srcdir" -maxdepth 4 -type f -name 'twilight' -perm -u+x -print -quit)"
  if [ -z "$bin" ]; then
    bin="$(find "$srcdir" -maxdepth 4 -type f -name 'twilight' -print -quit)"
  fi
  [ -n "$bin" ] || { echo "twilight binary not found" >&2; return 1; }
  install -Dm755 "$bin" "$pkgdir/usr/bin/twilight"
  local ui
  ui="$(find "$srcdir" -maxdepth 4 -type f -name 'twilight-ui' -perm -u+x -print -quit)"
  if [ -n "$ui" ]; then install -Dm755 "$ui" "$pkgdir/usr/bin/twilight-ui"; fi
  install -Dm644 "$srcdir/logo.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/twilightmc.png"
  install -Dm644 "$srcdir/logo.png" "$pkgdir/usr/share/pixmaps/twilightmc.png"
  local readme lic
  readme="$(find "$srcdir" -maxdepth 4 -type f -name 'README.md' -print -quit)"
  lic="$(find "$srcdir" -maxdepth 4 -type f -name 'LICENSE.md' -print -quit)"
  if [ -n "$readme" ]; then install -Dm644 "$readme" "$pkgdir/usr/share/doc/twilightmc-star-bin/README.md"; fi
  if [ -n "$lic" ]; then install -Dm644 "$lic" "$pkgdir/usr/share/licenses/twilightmc-star-bin/LICENSE.md"; fi
}
