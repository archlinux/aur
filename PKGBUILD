# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=arrowdl
pkgver=4.2.3
pkgrel=1
pkgdesc="A mass download manager that helps you to select, organize, prioritize and run your downloads in parallel."
arch=('x86_64')
url="https://www.arrow-dl.com"
license=('LGPL-3.0-or-later AND CC-BY-SA-3.0')
depends=(
  'hicolor-icon-theme'
  'libgcc'
  'libstdc++'
  'openssl'
  'qt6-base'
  'yt-dlp'
)
makedepends=(
  # 'boost'
  'cmake'
  'desktop-file-utils'
  # 'git'
  'qt6-tools'
)
conflicts=('downzemall')
install="$pkgname.install"
source=("$pkgname-$pkgver.tar.gz::https://github.com/setvisible/ArrowDL/archive/v$pkgver.tar.gz"
        'openssl-path.patch'
        'libtorrent-rasterbar.patch')
sha256sums=('ac40d60df83227256816f11a9e10c878029463063999424b45a9a14294b777e3'
            '6518c476b9b1782a46889d785401ac8c7ef9e29bcf783945e12bed93e89cad04'
            '37060cac03e4a40eba1a348784bbe0c749efe03d045a4273cd343e52592ba817')

prepare() {
  cd "ArrowDL-$pkgver"

  # Set OpenSSL path
  patch -Np1 -i ../openssl-path.patch

  # Fix invalid use of incomplete types
  # Fix ‘name_length’ was not declared in this scope
  patch -Np1 -i ../libtorrent-rasterbar.patch

  # Set absolute path to app directory
  sed -i 's|ABSOLUTE/PATH/TO/APP/DIRECTORY|opt/arrowdl|g' \
    web-extension/launcher/unix/*.json

  # Set StartupWMClass
  desktop-file-edit --set-key=StartupWMClass --set-value="$pkgname" \
    installer/unix/appimage/ArrowDL.desktop
}

build() {
  local cmake_options=(
    -B build
    -S "ArrowDL-$pkgver"
    -W no-author
    -D CMAKE_BUILD_TYPE='RelWithDebInfo'
    -D CMAKE_INSTALL_PREFIX="/opt/$pkgname"
    -D CMAKE_SKIP_RPATH='YES'
    -D BUILD_TESTS='OFF'
  )
  cmake "${cmake_options[@]}"
  cmake --build build
}

package() {
  install -Dm755 build/src/ArrowDL -t "$pkgdir/opt/$pkgname/"
  install -Dm755 build/web-extension/launcher/launcher -t "$pkgdir/opt/$pkgname/"
  install -Dm644 build/src/*.qm -t "$pkgdir/opt/$pkgname/locale/"

  cd "ArrowDL-$pkgver"
  install -Dm644 web-extension/launcher/unix/launcher-manifest-chrome.json \
    "$pkgdir/etc/chromium/native-messaging-hosts/com.arrowdl.extension.json"
  install -Dm644 web-extension/launcher/unix/launcher-manifest-firefox.json \
    "$pkgdir/usr/lib/mozilla/native-messaging-hosts/com.arrowdl.extension.json"

  install -Dm644 src/resources/logo/LICENSE.txt \
    "$pkgdir/usr/share/licenses/$pkgname/LOGO_LICENSE.txt"

  install -Dm644 installer/unix/appimage/ArrowDL.desktop -t \
    "$pkgdir/usr/share/applications/"

  install -Dm644 src/resources/logo/ArrowDL.svg -t \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
  for i in 16 24 32 48 64 128 256 512 1024; do
    install -Dm644 "src/resources/logo/icon${i}.png" \
      "$pkgdir/usr/share/icons/hicolor/${i}x${i}/apps/ArrowDL.png"
  done

  install -d "$pkgdir/usr/bin"
  ln -s "/opt/$pkgname/ArrowDL" "$pkgdir/usr/bin/"

  # Use system yt-dlp
  ln -s /usr/bin/yt-dlp "$pkgdir/opt/$pkgname/"

  # Allow write permissions to queue.json
  touch "$pkgdir/opt/$pkgname/queue.json"
  chmod 777 "$pkgdir/opt/$pkgname/queue.json"
}
