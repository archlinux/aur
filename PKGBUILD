# Maintainer: Aleksana <me@aleksana.moe>

pkgname=crychic-git
pkgver=0
epoch=1
pkgrel=2
pkgdesc='Crychic Matrix client'
arch=('x86_64' 'aarch64')
url='https://github.com/crychic-dev/crychic'
license=('AGPL-3.0-or-later' 'GPL-3.0-or-later')
depends=(
  'cairo'
  'fontconfig'
  'glib2'
  'glibc'
  'gtk4>=4.14'
  'hicolor-icon-theme'
  'libepoxy'
  'libgcc'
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
  'cargo'
  'git'
  'go'
)
provides=('crychic')
conflicts=('crychic')
options=('!strip' '!debug')
# Pin the same sources as nix/pkgs/crychic-tinyasr/source.json without the 1.27 GiB of models.
_tinyasr_rev=39021c5372df3d311c9968583c60331e03ab097b
_tinyasr_files=(
  Cargo.toml LICENSE
  src/{compat,context,fbank,ffi,file,kernels,lib,model,no_std_runtime,onnx}.rs
  src/{par,pool,session,text,tinypar,vad,zapformer}.rs
  src/lid/{ffi,gemm,mod}.rs
)
source=("git+$url.git")
for _file in "${_tinyasr_files[@]}"; do
  source+=("tinyasr-$_tinyasr_rev-${_file//\//-}::https://raw.githubusercontent.com/dkaraush/tinyasr/$_tinyasr_rev/$_file")
done
sha256sums=('SKIP'
            '2f378d093bc0744cf771ef8b8ffc86ed10f898d5925710da5871f417bba48c44'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            '614383a0ce7af31c866327faba418dab9911cd3c3124088af0a0e08b625fc3f0'
            '0532367a667e7239d198368f196b5be100102c4835544988f201de58a89ab531'
            '890d44a9b95c8713578043099470f6eb9c85f06bf65629a12eaba48e6a86b1f0'
            '353a6fa6b764f3860819cd976e811615df386f329b087ba0197a2d97574912ed'
            '5eda0b1b404576e085e2c12d82214f4dd0b97373c0f0c1d6054ef760a1ecc4ad'
            '4d47ec9d2dccd5a5d1a97a9d86f155604392ae9f19b8d9da357fb84e36f6e08b'
            'ca2a8fb8882f19071f30cc39184c22e3e5949ce3cd04a2841529a6a7dfaeab08'
            'ad99b47f7e30680a27dff64a12d36dddd22c01a65fab979826830461de5bac96'
            '33009222938f7172063f71c39ee6827112b08f41ca6ffc5d94676c7a70f597e7'
            '0317d82b2f81170f25415414efe17d28d341ffe9150f78d665255a1a03ee0245'
            '3549556d97823388fa3270cc1620687265a1fd7fafe4bd8b07ff99a20d21c05c'
            '9d4519d57b8d08dfcca6f54c05cb25c200ad59b3e8a228733bffa9c4e9926e24'
            '1a5e2778bfc1f4bb550ed55d8299c759e45f5fadb90a6ef24c5b940d302b3285'
            '2e4042106043cf88d0353242b1ae67ea4922e1cbea4c97b443ce86d08013f3d2'
            '0ecdbedf6b90130b2c075ea3daa425decc0f2a87e8d0f306e78a644c487ea694'
            'edc328e0feb44cade8e3d4678bd666413e79c427328815f5d825bde184d2a819'
            '45c60a80cbef8e01ff36adfeca3df5edd9d924c8a241f7d2cc0a51a2526ca984'
            '868efbf536ffe2bff50483eb9671a2dc0aaf35f7629926f7d1f97ab9db9b897a'
            '96caced11bfc060be46114b151ea1289dd1b60891a49ff1754cfcb9ff3d8ccfa'
            'be8a8d08ce817d1617fa7d07f7d119a3efdf839cd8177856f458269746d00934')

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
  local _file
  for _file in "${_tinyasr_files[@]}"; do
    install -Dm644 "tinyasr-$_tinyasr_rev-${_file//\//-}" "tinyasr/$_file"
  done

  cd crychic
  export GOENV=off
  export GOFLAGS='-mod=readonly -modcacherw'
  go mod download
}

build() {
  cargo rustc --manifest-path tinyasr/Cargo.toml --target-dir tinyasr/target \
    --release --offline --lib --crate-type cdylib --features c-api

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
  export CRYCHIC_TINYASR="$srcdir/tinyasr/target/release"
  cd crychic
  export GOENV=off
  export CGO_ENABLED=0
  export GOFLAGS='-trimpath -mod=readonly -modcacherw'
  go test -tags 'goolm,sqlite_fts5' ./...
}

package() {
  cd crychic

  # Crychic looks for its private TinyASR library beside the executable.
  install -Dm755 build/crychic "$pkgdir/usr/lib/crychic/crychic"
  install -Dm755 "$srcdir/tinyasr/target/release/libtinyasr.so" "$pkgdir/usr/lib/crychic/libtinyasr.so"
  install -Dm644 "$srcdir/tinyasr/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/tinyasr/LICENSE"
  install -d "$pkgdir/usr/bin"
  ln -s ../lib/crychic/crychic "$pkgdir/usr/bin/crychic"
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
