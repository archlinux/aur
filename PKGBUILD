# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

pkgname=hybridsocial-app
pkgver=0.1.0beta.15
pkgrel=1
pkgdesc="Official HybridSocial app, a decentralized social network federated over ActivityPub"
arch=('x86_64')
url="https://github.com/qfiber/hybridsocial-app"
license=('AGPL-3.0-only' 'BSD-3-Clause')
depends=('at-spi2-core'
         'cairo'
         'fontconfig'
         'gdk-pixbuf2'
         'glib2'
         'glibc'
         'gtk3'
         'hicolor-icon-theme'
         'libepoxy'
         'libgcc'
         'libglvnd'
         'libsecret'
         'libstdc++'
         'mpv'
         'pango'
         'zlib')
makedepends=('clang'
             'cmake'
             'ffmpeg'
             'fvm'
             'git'
             'ninja'
             'unzip')
optdepends=('xdg-utils: open links in the browser'

            'ffmpeg: record voice messages'
            'libpulse: record voice messages'

            'org.freedesktop.secrets: keep signed-in accounts'

            'xdg-desktop-portal: file picker'
            'zenity: file picker')
_tag=${pkgver/beta/-beta}
_flutterver=3.50.3
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$_tag.tar.gz")
sha256sums=('685a5985f48e1fd8c4ce29c15a03db446adca6d3466e9b883cd9ff1693b9196c')

build() {
  cd "$pkgname-$_tag"
  export FVM_CACHE_PATH="$srcdir/fvm-cache" PUB_CACHE="$srcdir/pub-cache"
  fvm install "$_flutterver" --fvm-skip-input
  fvm spawn "$_flutterver" --disable-analytics
  fvm spawn "$_flutterver" build linux --release --dart-define=NO_UPDATES=true
}

check() {
  cd "$pkgname-$_tag"
  export FVM_CACHE_PATH="$srcdir/fvm-cache" PUB_CACHE="$srcdir/pub-cache"
  fvm spawn "$_flutterver" test
}

package() {
  cd "$pkgname-$_tag"
  local _id=com.qfiber.hybridsocial
  install -d "$pkgdir"/usr/lib/$pkgname "$pkgdir"/usr/bin
  cp -a build/linux/x64/release/bundle/. "$pkgdir"/usr/lib/$pkgname/
  # For Android only, and it would ask for Java here
  rm -f "$pkgdir"/usr/lib/$pkgname/lib/libdartjni.so
  ln -s /usr/lib/$pkgname/hybridsocial "$pkgdir"/usr/bin/hybridsocial
  install -Dm644 packaging/linux/$_id.desktop -t "$pkgdir"/usr/share/applications/
  install -d "$pkgdir"/usr/share/metainfo
  sed "s/@VERSION@/$_tag/; s/@DATE@/$(date -u -d @"${SOURCE_DATE_EPOCH:-$(date +%s)}" +%F)/" packaging/linux/$_id.metainfo.xml > "$pkgdir"/usr/share/metainfo/$_id.metainfo.xml
  for _size in 128 256 512; do
    install -d "$pkgdir"/usr/share/icons/hicolor/${_size}x$_size/apps
    ffmpeg -loglevel error -i linux/app-icon.png -vf "scale=$_size:$_size:flags=lanczos" -pix_fmt rgba "$pkgdir"/usr/share/icons/hicolor/${_size}x$_size/apps/$_id.png
  done
  install -Dm644 "$srcdir"/fvm-cache/versions/$_flutterver/LICENSE "$pkgdir"/usr/share/licenses/$pkgname/Flutter-LICENSE.txt
}
