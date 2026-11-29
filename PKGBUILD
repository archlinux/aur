# Maintainer: TwilightMC OSS <https://github.com/BlackCatOfficialytb/TwilightMC-OSS>
pkgname=twilightmc-bolide-bin
pkgver=0.7.1~alpha
pkgrel=1
pkgdesc="TwilightMC launcher (Bolide alpha)"
arch=('x86_64')
url="https://github.com/BlackCatOfficialytb/TwilightMC-OSS"
license=('AGPL-3.0-only' 'Apache-2.0')
depends=('webkit2gtk-4.1' 'gtk3' 'openssl' 'alsa-lib' 'dbus')
provides=('twilightmc' 'twilightmc-bin')
conflicts=('twilightmc' 'twilightmc-bin')
options=('!strip' '!debug')
source=("twilight-alpha-v0.7.1-linux-gcc-x86_64.tar.zst::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/releases/download/alpha-v0.7.1/twilight-alpha-v0.7.1-linux-gcc-x86_64.tar.zst"
        "logo.png::https://github.com/BlackCatOfficialytb/TwilightMC-OSS/blob/main/crates/twilight-ui/ui/public/logo.png?raw=true")
sha256sums=('48ab0b74c24ea481188a2d36081e12ab2cb289a84e2f7f4325b68e7329eab494'
            'SKIP')

package() {
  cd "$srcdir"
  tar -xf "twilight-alpha-v0.7.1-linux-gcc-x86_64.tar.zst"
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
  if [ -n "$readme" ]; then install -Dm644 "$readme" "$pkgdir/usr/share/doc/twilightmc-bolide-bin/README.md"; fi
  if [ -n "$license" ]; then install -Dm644 "$license" "$pkgdir/usr/share/licenses/twilightmc-bolide-bin/LICENSE.md"; fi
}
