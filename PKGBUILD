# Maintainer: xmengnet <my@liyp.cc>

pkgname=bowel
pkgver=0.6.1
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

_mihomo_ver=1.19.35
# The geo data upstream bundles, at the meta-rules-dat commit that release
# shipped: mihomo refreshes it from its own URL once a day.
_geo_commit=c79532091ad4c0b0b6926a9b511fe1119e1fd804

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
sha256sums=('7dfb15ec84d2613db306c50ef684fee25a364535e1ddce10b52e3eac0fb71f11'
            '7b515887b3f49b35cfde09b4cdcf8680822fa13f1c24cc6077aea4543fd9b269'
            '97b7c2f483c4a91aab9dd93e796d7c7993c57ad312a7f466cf792813e8492e57'
            'e12ba99db5c0d551c32d1701e86e06827942c2e87e675570cdcffacc08fa5647'
            '7089e70d6c21999e7b307a088e2a53c44bdffedda82f2fd6b82c8746246c40ff'
            '237dffb8959c137621128de660b00185f2b67cfe3addce733c6e1173ca277117')
sha256sums_x86_64=('1230ba33f77f9da3a79583a4ebaacf12c4fb61884a4e9f178e96ced3f685f72a')
sha256sums_aarch64=('c905e5b269be631c0b0335ea23e26693d168f01ffc6bedcd818f6e7fa86fcf94')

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
