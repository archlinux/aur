# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

pkgname=hybridsocial-app
pkgver=0.1.0beta.17
pkgrel=3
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
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$_tag.tar.gz"
        "show-after-hide.patch"
        "skip-exit-handlers.patch")
sha256sums=('9dab5cb8cdd33f56bc37d84ad2184a7849485cade566f0261df70f47d2fbad81'
            'bf84e6024985f1db3b462b06e846f8ac9644216f2d96fbe1562157a9caf6e232'
            '54e07b27542e510a85aaa0871b37c502bcb4d8a5b7b50b3b09aba57290ae7362')

prepare() {
  cd "$pkgname-$_tag"
  # Close the window on Quit in the tray menu, so Flutter stops before exit
  sed -i '/^  g_application_quit($/{N;s/.*/  gtk_widget_destroy(GTK_WIDGET(user_data));/}' linux/runner/my_application.cc
  # Draw the window again when it comes back from the tray on Wayland (stays black otherwise)
  patch -Np1 -i "$srcdir"/show-after-hide.patch
  # Leave without the exit handlers: Flutter destroys its OpenGL context while it is current, and the NVIDIA driver crashes on it at exit
  patch -Np1 -i "$srcdir"/skip-exit-handlers.patch
}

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
