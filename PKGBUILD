# Maintainer: TwilightMC OSS <https://github.com/BlackCatOfficialytb/TwilightMC-OSS>
pkgname=twilightmc-snapshot-bin
pkgver=0.8.0~snapshot.20261129.1ff0eb2
pkgrel=1
pkgdesc="TwilightMC launcher (snapshot)"
arch=('x86_64')
url="https://github.com/BlackCatOfficialytb/TwilightMC-OSS"
license=('AGPL-3.0-only' 'Apache-2.0')
depends=('webkit2gtk-4.1' 'gtk3' 'openssl' 'alsa-lib' 'dbus')
provides=('twilightmc' 'twilightmc-bin')
conflicts=('twilightmc' 'twilightmc-bin')
options=('!strip' '!debug')
source=("twilight-snapshot-v0.8.0-29112026-1ff0eb2-linux-gcc-x86_64.tar.zst::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/releases/download/snapshot/twilight-snapshot-v0.8.0-29112026-1ff0eb2-linux-gcc-x86_64.tar.zst"
        "logo.png::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/blob/main/crates/twilight-ui/ui/public/logo.png?raw=true")
sha256sums=('45edbf6f38f3e840b0e80342e3c4fdaaec1641b9855af80026ff60de9993c1e9'
            'SKIP')

package() {
  cd "$srcdir"
  tar -xf "twilight-snapshot-v0.8.0-29112026-1ff0eb2-linux-gcc-x86_64.tar.zst"
  local bin
  bin="$(find "${srcdir}" -maxdepth 3 -type f -name 'twilight' -print -quit)"
  [ -n "$bin" ] || { echo "twilight binary not found" >&2; return 1; }
  install -Dm755 "$bin" "$pkgdir/usr/bin/twilight"
  local ui
  ui="$(find "${srcdir}" -maxdepth 3 -type f -name 'twilight-ui' -print -quit)"
  if [ -n "$ui" ]; then install -Dm755 "$ui" "$pkgdir/usr/bin/twilight-ui"; fi
  install -Dm644 "$srcdir/logo.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/twilightmc.png"
  local readme license
  readme="$(find "${srcdir}" -maxdepth 3 -type f -name 'README.md' -print -quit)"
  license="$(find "${srcdir}" -maxdepth 3 -type f -name 'LICENSE.md' -print -quit)"
  if [ -n "$readme" ]; then install -Dm644 "$readme" "$pkgdir/usr/share/doc/twilightmc-snapshot-bin/README.md"; fi
  if [ -n "$license" ]; then install -Dm644 "$license" "$pkgdir/usr/share/licenses/twilightmc-snapshot-bin/LICENSE.md"; fi
}
