# Maintainer: xmengnet <my@liyp.cc>

pkgname=bowel
pkgver=0.5.10
pkgrel=1
pkgdesc='Desktop client for the mihomo proxy core, for non-commercial use'
arch=('x86_64' 'aarch64')
url='https://github.com/21stware/bowel'
license=('PolyForm-Noncommercial-1.0.0')
# Since 0.5.0 the interface is GTK 4, which the binary loads when it opens its
# window; WebKitGTK is loaded only for a web view, which this release has none.
depends=('glibc' 'gtk4>=4.14' 'hicolor-icon-theme')
# From 0.5.3 the release recommends these two as well: both are loaded when
# found, for the keyring and the tray icon.
optdepends=(
  'gtk4-layer-shell: put the window of the app in the layer shell of Wayland'
  'libsecret: store secrets in the system keyring'
  'libayatana-appindicator: show a tray icon'
)
conflicts=('bowel-bin' 'bowel-git')
makedepends=('go>=1.27.3')
# The app updates itself by replacing the files named in .mygo-files, and its
# update deltas are made against the executable mygo build produced.
options=('!strip' '!debug')

_mihomo_ver=1.19.34
# The geo data upstream bundles, at the meta-rules-dat commit that release
# shipped: mihomo refreshes it from its own URL once a day.
_geo_commit=1e3306cd6e737c7c35c48d8c8297f9cb79d1fb8c

source=(
  "$pkgname-$pkgver.tar.gz::https://github.com/21stware/bowel/archive/v$pkgver.tar.gz"
  "LICENSE-$pkgver::https://raw.githubusercontent.com/21stware/bowel/v$pkgver/LICENSE"
  "PACKAGING-EXCEPTION.md::https://raw.githubusercontent.com/21stware/bowel/v$pkgver/PACKAGING-EXCEPTION.md"
  "mihomo-v$_mihomo_ver-source.tar.gz::https://github.com/21stware/bowel/releases/download/v$pkgver/mihomo-v$_mihomo_ver-source.tar.gz"
  "geosite.dat::https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/$_geo_commit/geosite.dat"
  "geoip-lite.dat::https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/$_geo_commit/geoip-lite.dat"
)
source_x86_64=("mihomo-$_mihomo_ver.gz::https://github.com/MetaCubeX/mihomo/releases/download/v$_mihomo_ver/mihomo-linux-amd64-v$_mihomo_ver.gz")
source_aarch64=("mihomo-$_mihomo_ver.gz::https://github.com/MetaCubeX/mihomo/releases/download/v$_mihomo_ver/mihomo-linux-arm64-v$_mihomo_ver.gz")
# makepkg would gunzip the core into a file named like the source tarball's
# top directory; prepare() writes it into the resources instead.
noextract=("mihomo-$_mihomo_ver.gz")
sha256sums=('71ca9148ca357d80b392481243644b4bc820c234fa477ae899359c2d06819e1a'
            '29674d8efb4bb229267c3036e3c11aa17857f167a34b8723450bb767c7284c3e'
            'fdd6b28f92ddd5735bd495bfa45629aa8e34692ca0ec7e8d0764998ae49d3494'
            'e3284a44f1052f1c454c90d418faa244516c2470bf232b455ea18fc4f5fa6028'
            '9a8ec164b9b9f15636d2f8c10ebb3340d39e9d54dd2a541e368aa55fd76b12ca'
            '0b2d80b71c59dd821f2ade2353cc1d88757692dcdd64c418619037cc526a0604')
sha256sums_x86_64=('223fab877e5795ce780ba39902e5f0b1113c1256ae244a7160f1165e017e9ccc')
sha256sums_aarch64=('daaf78a6240a282cdfd75bcbf98fe321f6bd52765cc29e79f344191198f0b50f')

if [[ $CARCH == x86_64 ]]; then
  _goarch=amd64
elif [[ $CARCH == aarch64 ]]; then
  _goarch=arm64
else
  echo "Unsupported architecture: $CARCH" >&2
  exit 1
fi

prepare() {
  cd "$pkgname-$pkgver"

  install -d "resources/linux-$_goarch/bin"
  gunzip -c "$srcdir/mihomo-$_mihomo_ver.gz" > "resources/linux-$_goarch/bin/mihomo"
  chmod 755 "resources/linux-$_goarch/bin/mihomo"

  # The geo data, under the names the core reads it by.
  install -d resources/geo
  install -m644 "$srcdir/geosite.dat" resources/geo/GeoSite.dat
  install -m644 "$srcdir/geoip-lite.dat" resources/geo/GeoIP.dat

  install -d resources/licenses/mihomo
  tar -xOzf "$srcdir/mihomo-v$_mihomo_ver-source.tar.gz" \
    "mihomo-$_mihomo_ver/LICENSE" > resources/licenses/mihomo/LICENSE
  cat > resources/licenses/mihomo/SOURCE.txt <<EOF
mihomo $_mihomo_ver
Copyright (C) the mihomo and Clash authors

This program is free software under the GNU General Public License, version 3.
See LICENSE in this folder. It comes with ABSOLUTELY NO WARRANTY.

Source code for this version:
  https://github.com/MetaCubeX/mihomo/tree/v$_mihomo_ver
A copy is installed with this package at:
  /usr/src/$pkgname/mihomo-v$_mihomo_ver-source.tar.gz
EOF
}

build() {
  cd "$pkgname-$pkgver"
  GOFLAGS=-buildvcs=false go tool mygo build -platform "linux/$_goarch" -o "$srcdir/build"
}

package() {
  cd "$pkgname-$pkgver"

  local _stage="$srcdir/build/linux-$_goarch"

  # Upstream's layout: the app and its resources live together in /opt, and an
  # in-app update replaces them in place.
  install -d "$pkgdir/opt/$pkgname"
  cp -a -- "$_stage/bowel" "$_stage/bin" "$_stage/fonts" "$_stage/geo" \
    "$_stage/icon.png" "$_stage/licenses" "$_stage/.mygo-files" "$pkgdir/opt/$pkgname/"
  find "$pkgdir/opt/$pkgname" -type d -exec chmod 755 {} +
  find "$pkgdir/opt/$pkgname" -type f -perm /111 -exec chmod 755 {} +
  find "$pkgdir/opt/$pkgname" -type f ! -perm /111 -exec chmod 644 {} +

  install -d "$pkgdir/usr/bin"
  ln -s "/opt/$pkgname/bowel" "$pkgdir/usr/bin/bowel"

  install -Dm644 "$_stage/bowel.desktop" "$pkgdir/usr/share/applications/bowel.desktop"
  install -Dm644 "$_stage/bowel-256x256.png" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/bowel.png"
  install -Dm644 "$_stage/bowel-512x512.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/bowel.png"

  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/PACKAGING-EXCEPTION.md" \
    "$pkgdir/usr/share/licenses/$pkgname/PACKAGING-EXCEPTION.md"

  # The bundled mihomo core is GPL-3.0; offer its matching source.
  install -Dm644 "$srcdir/mihomo-v$_mihomo_ver-source.tar.gz" \
    "$pkgdir/usr/src/$pkgname/mihomo-v$_mihomo_ver-source.tar.gz"
}
