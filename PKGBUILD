# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=GT-SALAT
pkgname=${_name,,}
pkgver=2.5.1
pkgrel=1
pkgdesc='Prayer times, adhan, dhikr and Quran desktop application'
arch=('any')
url="https://github.com/SalehGNUTUX/$_name"
license=('GPL-3.0-or-later'
         'CC-BY-4.0'
         'ODbL-1.0'
         'OFL-1.1'
         'Ubuntu-font-1.0'
         'LicenseRef-KFGQPC'
         'LicenseRef-AALMAGHRIBI')
depends=('dbus'
         'electron'
         'glib2'
         'hicolor-icon-theme'
         'libnotify'
         'libpulse'
         'which')
makedepends=('nodejs'
             'npm')
optdepends=('mpv: play sounds (recommended)'
            'ffmpeg: play sounds'
            'vlc: play sounds'
            'sox: play sounds'
            'vorbis-tools: play sounds')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/$_name-$pkgver.tar.gz"
        "$pkgname.sh"
        "$pkgname.desktop")
sha256sums=('3a3d9bfd527abe362c7e30c3a04caf696e0fac017b52677cb10478c2b1f973cc'
            '171a5eadd69efe107b7984e4f85a63acf8416d5733f1c1c9717d4edca87de18a'
            '1f068ebe661610a93885f1de598e16239ad5945507bbcdc9a357685c8e79378a')

prepare() {
  cd "$_name-$_name-$pkgver/$_name"
  # Start the launcher at login: the executable is Arch's Electron here, which needs the path of the application
  sed -i "s|return app.getPath('exe');|return '/usr/bin/gt-salat';|" electron/autostart.ts
}

build() {
  cd "$_name-$_name-$pkgver/$_name"
  export npm_config_cache="$srcdir"/npm-cache
  npm ci --ignore-scripts --no-audit --no-fund
  npx vite build
}

check() {
  cd "$_name-$_name-$pkgver/$_name"
  export npm_config_cache="$srcdir"/npm-cache
  npm run typecheck
}

package() {
  cd "$_name-$_name-$pkgver/$_name"
  export npm_config_cache="$srcdir"/npm-cache
  npm prune --omit=dev --ignore-scripts --no-audit --no-fund
  install -d "$pkgdir"/usr/lib/$pkgname
  cp -r --no-preserve=ownership dist dist-electron node_modules package.json resources "$pkgdir"/usr/lib/$pkgname/
  find "$pkgdir"/usr/lib/$pkgname/node_modules -type d -empty -delete
  install -Dm644 resources/content/{fonts,places}.LICENSE.txt -t "$pkgdir"/usr/share/licenses/$pkgname/
  install -Dm755 "$srcdir"/$pkgname.sh "$pkgdir"/usr/bin/$pkgname
  install -Dm644 "$srcdir"/$pkgname.desktop -t "$pkgdir"/usr/share/applications/
  local _size
  for _size in 16 24 32 48 64 128 256 512; do
    install -Dm644 build/icons/prayer-icon-$_size.png "$pkgdir"/usr/share/icons/hicolor/${_size}x$_size/apps/$pkgname.png
  done
}
