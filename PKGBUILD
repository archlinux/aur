# Maintainer: TwilightMC OSS <https://github.com/BlackCatOfficialytb/TwilightMC-OSS>
pkgname=twilightmc-snapshot-bin
pkgver=0.8.0~snapshot.20261130.ce73b41
pkgrel=1
pkgdesc="TwilightMC launcher (snapshot)"
arch=('x86_64')
url="https://github.com/BlackCatOfficialytb/TwilightMC-OSS"
license=('AGPL-3.0-or-later' 'Apache-2.0')
depends=('webkit2gtk-4.1' 'gtk3' 'openssl' 'alsa-lib' 'dbus')
provides=('twilightmc' 'twilightmc-bin')
conflicts=('twilightmc' 'twilightmc-bin')
options=('!strip' '!debug')
source=('twilight-snapshot-v0.8.0-30112026-ce73b41-linux-gcc-x86_64.tar.zst::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/releases/download/snapshot/twilight-snapshot-v0.8.0-30112026-ce73b41-linux-gcc-x86_64.tar.zst'
        'logo.png::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/blob/main/crates/twilight-ui/ui/public/logo.png?raw=true')
sha256sums=('dc42bd92477762359fdaae5b130f8eb03bf101f65d57e9651af34086da96d336'
            'SKIP')

package() {
  cd "$srcdir" || return 1
  tar -xf 'twilight-snapshot-v0.8.0-30112026-ce73b41-linux-gcc-x86_64.tar.zst'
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
  if [ -n "$readme" ]; then install -Dm644 "$readme" "$pkgdir/usr/share/doc/twilightmc-snapshot-bin/README.md"; fi
  if [ -n "$lic" ]; then install -Dm644 "$lic" "$pkgdir/usr/share/licenses/twilightmc-snapshot-bin/LICENSE.md"; fi
}
