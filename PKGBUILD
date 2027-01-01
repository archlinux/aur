# Maintainer: Utku Helvacı

# Respacks are the zip files with the songs and images. The four default ones are
# loaded from the author's site. To bundle them instead, for example to use the
# app offline, download them next to this PKGBUILD before running makepkg:
#
#   for p in Defaults_v5.0_Opaque 'CharPackage v0.03 Opaque' Huesless_v0.11 HuesMixA; do
#     curl -fL "https://0x40.mon.im/respacks/${p// /%20}.zip" -o "$p.zip"
#   done
#
# Any other .zip found here is bundled too and loaded along with the default ones.
# For example, these add 100 songs and 272 images (106 MiB):
#
#   for p in '0x40 Hues of Horror' 420 AprilHues Grayscale HuesMixB IntegralStoryMix \
#            PackShit Royalty ShuttersPack Thistle Tylup WeekendInsideMix Xmas; do
#     curl -fL "https://cdn.0x40hu.es/respacks/${p// /%20}.zip" -o "$p.zip"
#   done
#
# They are from the app's online list, https://cdn.0x40hu.es/getRespacks.php. The
# rest of that list is flwpck, which is NSFW, and other versions of the default
# packs: CharPackagev0.03, Defaults_v5.0, DefaultsHQ and HuesMixA.
#
# The app loads every bundled pack when it starts, so each one costs some memory.
#
# AUR helpers have their own copy of this directory, for example
# ~/.cache/paru/clone/0x40-web, so with those the packs have to be there.

pkgname=0x40-web
pkgver=5.4
pkgrel=3
pkgdesc="HTML5 clone of the 0x40 Hues Flash: images and colours that change to the music"
arch=('any')
url="https://github.com/mon/0x40-web"
license=('MIT')
_online=https://0x40.mon.im/respacks
depends=('hicolor-icon-theme' 'iproute2' 'python' 'xdg-utils')
makedepends=('nodejs' 'npm')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "$pkgname.py"
        "$pkgname.desktop"
        "$pkgname.svg")
sha512sums=('7e40ba8010c05f06fff2ba65f6c9d2fe92241d5d895eab4cbeec301f2eb4c9c8510c695bd0a25bf2d53fd8c73cd29facccb6811384e259673d9662c70b02a60f'
            '6514a8f1c716d063a42bc902dc19c2c2d9dd242dc698eda37201462beb320978c99d4920146e25d2c1e6a921f154edacd532d3ffd65173684088a8e71f5bd920'
            'a083897918de414d02616181e778b91b89f6ed61c12c673658b4818fe09f8df2e11606e526d76e79ad84c439f89fe4a57965514fc2017a1507ebaf463a50f1cf'
            'aa6e4a483f058564eb5d6766ac9a601f091751513da03edb33b58309445f99ff8be38a0cb903ee9c938aa40d076dd6c4642e6d59ccd3e2b55a8bfc6eac17823a')

prepare() {
  cd "$pkgname-$pkgver"

  # Upstream ships no respacks (songs and images), so load the default ones from
  # the author's site, which allows cross-origin requests
  sed -i "s|\"\./respacks/|\"$_online/|" index.html

  npm ci --cache "$srcdir/npm-cache" --ignore-scripts --no-audit --no-fund

  # webpack would replace this with the absolute path of the build directory
  sed -i 's|import\.meta\.url|location.href|' node_modules/@zip.js/zip.js/lib/zip-fs.js
}

build() {
  cd "$pkgname-$pkgver"
  npx --no webpack
}

package() {
  install -Dm755 "$pkgname.py" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "$pkgname.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm644 "$pkgname.svg" -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"

  cd "$pkgname-$pkgver"
  install -d "$pkgdir/usr/share/webapps"
  cp -r dist "$pkgdir/usr/share/webapps/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"

  # Bundle the local respacks (see the top of this file). They are not in
  # source=(), because that would also add them to .SRCINFO.
  cd "$pkgdir/usr/share/webapps/$pkgname"
  local pack name url page="$(<index.html)"
  for pack in "$startdir"/*.zip; do
    [[ -f $pack ]] || continue
    name=${pack##*/}
    name=${name//%20/ } # curl -O leaves these in
    url=./respacks/$(node -p 'encodeURIComponent(process.argv[1])' -- "$name")
    install -Dm644 "$pack" "respacks/$name"

    if [[ $page == *"\"$_online/$name\""* ]]; then
      page=${page/"$_online/$name"/"$url"}
    else
      page=${page/'core = new HuesCore'/"defaults.respacks.push(\"$url\"); core = new HuesCore"}
    fi
    [[ $page == *"\"$url\""* ]] # Fails the build if upstream changed index.html
  done
  echo "$page" > index.html
}
