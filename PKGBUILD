# Maintainer: Aleksana <me@aleksana.moe>

pkgname=crychic-git
pkgver=0
epoch=1
pkgrel=1
pkgdesc='Crychic Matrix client'
arch=('x86_64' 'aarch64')
url='https://github.com/crychic-dev/crychic'
license=('AGPL-3.0-or-later')
depends=(
  'cairo'
  'fontconfig'
  'glib2'
  'gtk4>=4.14'
  'hicolor-icon-theme'
  'libepoxy'
  'libglvnd'
  'pango'
  # nsgo-media dlopens FFmpeg 9's libraries.
  'libavcodec.so=63-64'
  'libavfilter.so=12-64'
  'libavformat.so=63-64'
  'libavutil.so=61-64'
  'libswresample.so=7-64'
  'libswscale.so=10-64'
)
optdepends=(
  'alsa-lib: audio output'
  'glycin: sandboxed image decoding'
  'gst-plugin-pipewire: screen sharing, camera access and QR scanning'
  'gst-plugins-bad: echo cancellation and noise suppression in calls'
  'gst-plugins-base: audio and video capture'
  'gst-plugins-good: PulseAudio and V4L2 capture'
  'gstreamer: calls and screen sharing'
  'icu: select Chinese and Japanese text word by word'
  'org.freedesktop.secrets: store login credentials in the system keyring'
  'xdg-desktop-portal: native file chooser and system settings integration'
)
makedepends=(
  'git'
  'go'
)
provides=('crychic')
conflicts=('crychic')
options=('!strip' '!debug')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd crychic
  if git describe --long --tags --abbrev=7 --match 'v*' >/dev/null 2>&1; then
    git describe --long --tags --abbrev=7 --match 'v*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    # main's VERSION is canary; epoch 1 keeps 0.rN above the 0.1.0.rN builds before it.
    printf '0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

prepare() {
  cd crychic
  export GOENV=off
  export GOFLAGS='-mod=readonly -modcacherw'
  go mod download
}

build() {
  cd crychic
  export GOENV=off
  export CGO_ENABLED=0
  export GOFLAGS='-trimpath -mod=readonly -modcacherw'

  local _appver _buildver _buildnum _shortrev _stamp _y _md _hms
  _appver=$(tr -d '[:space:]' < VERSION)
  _shortrev=$(git rev-parse --short=7 HEAD)
  IFS=' ' read -r _stamp _y _md _hms < <(
    TZ=UTC0 git show -s --format='%cd' --date=format-local:'%Y%m%d.%H%M%S %Y %m%d %H%M%S' HEAD
  )
  _buildnum="$((10#$_y)).$((10#$_md)).$((10#$_hms))"
  if [ "$_appver" = canary ]; then
    _buildver="canary-$_stamp-$_shortrev"
  else
    _buildver="$_appver"
  fi

  mkdir -p build
  local _build=$PWD/build
  go generate ./internal/locales
  (
    cd cmd/crychic
    go tool nsgo licenses -o "$_build/THIRD_PARTY_NOTICES.txt" -overlay "$_build/notices"
  )
  # nsgo licenses ignores engine/SQLCIPHER-LICENSE because its prefix is SQLCIPHER.
  local _sqlcipher_lic _notices_expr
  _sqlcipher_lic=$(go list -m -f '{{.Dir}}' github.com/liustack/sqlite)/engine/SQLCIPHER-LICENSE
  if [ -f "$_sqlcipher_lic" ] && ! grep -q 'ZETETIC LLC' "$_build/THIRD_PARTY_NOTICES.txt"; then
    {
      printf '\nSQLCipher\n---------\n\nLicense: BSD-3-Clause\n\n'
      cat "$_sqlcipher_lic"
    } >> "$_build/THIRD_PARTY_NOTICES.txt"
    _notices_expr=$(sed -n 's/^func init() { core\.SetBundledThirdPartyNotices(\(.*\)) }$/\1/p' "$_build/notices/zz_nsgo_notices.go")
    [ -n "$_notices_expr" ] || return 1
    {
      printf '// Written by nsgo: the app'\''s third-party notices.\n\n'
      printf 'package main\n\n'
      printf 'import "github.com/nsgo-dev/nsgo/core"\n\n'
      printf 'func init() { core.SetBundledThirdPartyNotices(%s + `\nSQLCipher\n---------\n\nLicense: BSD-3-Clause\n\n' "$_notices_expr"
      tr -d '\r`' < "$_sqlcipher_lic"
      printf '`) }\n'
    } > "$_build/notices/zz_nsgo_notices.go.tmp"
    mv "$_build/notices/zz_nsgo_notices.go.tmp" "$_build/notices/zz_nsgo_notices.go"
  fi
  export GOFLAGS="$GOFLAGS -overlay=$_build/notices/overlay.json"
  go build -tags 'goolm sqlite_fts5' \
    -ldflags "-s -w \
      -X github.com/nsgo-dev/nsgo/core.appName=Crychic \
      -X github.com/nsgo-dev/nsgo/core.appID=crychic.moe \
      -X github.com/nsgo-dev/nsgo/core.appVersion=$_buildver \
      -X github.com/nsgo-dev/nsgo/core.appBuild=$_buildnum \
      -X github.com/nsgo-dev/nsgo/core.appRelease=1 \
      -X crychic.buildVersion=$_buildver \
      -X crychic.buildCommit=$_shortrev \
      -X github.com/nsgo-dev/nsgo/internal/backend.singleInstance=strict" \
    -o build/crychic ./cmd/crychic

  sed -e "s|[@]appID[@]|crychic.moe|g" \
      -e "s|[@]description[@]|$pkgdesc|g" \
    assets/contrib/linux/crychic.moe.desktop.in > build/crychic.moe.desktop
  sed -e "s|[@]metainfoID[@]|moe.crychic.crychic|g" \
      -e "s|[@]appID[@]|crychic.moe|g" \
      -e "s|[@]description[@]|$pkgdesc|g" \
    assets/contrib/linux/moe.crychic.crychic.metainfo.xml.in > build/moe.crychic.crychic.metainfo.xml
}

check() {
  cd crychic
  export GOENV=off
  export CGO_ENABLED=0
  export GOFLAGS='-trimpath -mod=readonly -modcacherw'
  go test -tags 'goolm,sqlite_fts5' ./...
}

package() {
  cd crychic

  install -Dm755 build/crychic "$pkgdir/usr/bin/crychic"
  install -Dm644 build/crychic.moe.desktop \
    "$pkgdir/usr/share/applications/crychic.moe.desktop"
  install -Dm644 build/moe.crychic.crychic.metainfo.xml \
    "$pkgdir/usr/share/metainfo/moe.crychic.crychic.metainfo.xml"
  install -Dm644 assets/logo/linux/hicolor/scalable/apps/crychic.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/crychic.moe.svg"
  install -Dm644 assets/logo/linux/hicolor/symbolic/apps/crychic-symbolic.svg \
    "$pkgdir/usr/share/icons/hicolor/symbolic/apps/crychic.moe-symbolic.svg"
  install -Dm644 LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 build/THIRD_PARTY_NOTICES.txt \
    "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.txt"
}
