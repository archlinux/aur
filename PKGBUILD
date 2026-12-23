# Maintainer: Jeremy MountainJohnson <jay@jskier.com>
pkgname=mdzip-studio
pkgver=1.10.0
pkgrel=1
pkgdesc='Desktop editor and validator for MDZip (.mdz) archives: Markdown, images and metadata in one file'
arch=('any')
url='https://github.com/mdzip-project/mdzip-studio'
license=('Apache-2.0')
_electron=electron42
depends=("$_electron" 'hicolor-icon-theme')
makedepends=('nodejs' 'npm')
optdepends=('pandoc-cli: import and export Word, EPUB, HTML and other formats')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'system-package.patch'
        'mdzip-studio.sh'
        'mdzip-studio.desktop'
        'mdzip-studio.xml')
sha256sums=('78d5f421a0382f2b53e0e4d4a63c12cbc5c475890a48efec39194f79e4024fbf'
            'fb2a88ae452c1b4462dd5f874772bd9d02311dbd39854b0a1bba355529778042'
            '7b5b2f065873efe0a3a8dee2e0561c277b887198ecbc22b428d13639ab196ef3'
            '91b36c73084ddba715ff0397c2e8730b667e1604b4dc4b856d9a90094faf2bfc'
            '7e841db3f667e72a7090a497673af685a51556d0e36808d30a798b3c7fa93188')

prepare() {
  cd "$pkgname-$pkgver"
  # Resolve bundled resources next to app.asar instead of inside the system
  # Electron, and leave updates to the package manager.
  patch -Np1 -i ../system-package.patch
  export ELECTRON_SKIP_BINARY_DOWNLOAD=1 npm_config_cache="$srcdir/npm-cache"
  npm ci --no-audit --no-fund
}

build() {
  cd "$pkgname-$pkgver"
  export NG_CLI_ANALYTICS=false npm_config_cache="$srcdir/npm-cache"
  # Upstream's "prebuild" hook, minus the Windows-only preview handler.
  node scripts/sync-version.js
  node scripts/generate-about-data.js
  npm run build:angular
  npx --no-install electron-builder --linux dir --publish never \
    -c.electronDist="/usr/lib/$_electron" \
    -c.electronVersion="$(</usr/lib/$_electron/version)"
}

check() {
  cd "$pkgname-$pkgver"
  export NG_CLI_ANALYTICS=false CI=true
  npx --no-install ng test --watch=false
  npm run test:electron
}

package() {
  cd "$pkgname-$pkgver"
  local _res=dist/linux-unpacked/resources
  install -Dm644 "$_res/app.asar" -t "$pkgdir/usr/lib/$pkgname/"
  cp -r --no-preserve=ownership,mode "$_res"/{file-icons,mdzip-pandoc} "$pkgdir/usr/lib/$pkgname/"

  install -Dm755 "$srcdir/$pkgname.sh" "$pkgdir/usr/bin/$pkgname"
  sed -i "s/@ELECTRON@/$_electron/" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "$srcdir/$pkgname.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm644 "$srcdir/$pkgname.xml" -t "$pkgdir/usr/share/mime/packages/"

  local _s
  for _s in 16 24 32 48 64 128 256 512; do
    install -Dm644 "build/icons/${_s}x${_s}.png" \
      "$pkgdir/usr/share/icons/hicolor/${_s}x${_s}/apps/$pkgname.png"
  done
  install -Dm644 build/file-icons/mdz.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/mimetypes/application-vnd.mdzip+zip.png"
  install -Dm644 CHANGELOG.md README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
