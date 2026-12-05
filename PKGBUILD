# Maintainer: n0yd <deehark87 at gmail dot com>
pkgname=decomp-buddy
pkgver=0.38.0
pkgrel=1
_electron=electron44
pkgdesc="Point it at a decomp/recomp repo; it sets the PC build up so you only drop in your game (built from source, system Electron)"
arch=('x86_64' 'aarch64')
url="https://github.com/TanookiStudios/decomp-buddy"
license=('GPL-3.0-only')
depends=("$_electron" 'git')
makedepends=('npm' 'nodejs')
optdepends=('nodejs: run the bundled cli.js')
options=('!strip' '!debug')
# Upstream's v$pkgver tag predates the 0.38.0 source commit, so pin the commit.
_commit=7df5fe150792fe81d933e807d1de56639b35bfb7
source=("$pkgname-$pkgver.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('3b46ae32ca3ab323e98a8d1c7aa85e5ca98d6e36278903300e458e111125e4cc')

prepare() {
  cd "$pkgname-$_commit"

  # Run from /usr/lib under the system Electron, app.isPackaged is false. Treat this
  # install as "packaged" for single-instance, the decompbuddy:// handler, autostart and
  # Add-to-Steam, but NOT for the self-updater (pacman owns updates).
  sed -i 's/app\.isPackaged/(app.isPackaged || !!process.env.DECOMP_SYSTEM_ELECTRON)/' \
    main.js src/main/background.js src/main/library.js
  # Autostart / Steam shortcuts should launch the wrapper, not the bare electron binary.
  sed -i 's/process\.env\.APPIMAGE ||/process.env.DECOMP_EXE || process.env.APPIMAGE ||/' src/main/background.js
  sed -i 's/env\.APPIMAGE ||/env.DECOMP_EXE || env.APPIMAGE ||/' src/steam.js
}

build() {
  cd "$pkgname-$_commit"
  export npm_config_cache="$srcdir/npm-cache"
  # Skip downloading Electron / electron-builder; only runtime deps are needed.
  ELECTRON_SKIP_BINARY_DOWNLOAD=1 npm ci --omit=dev --no-audit --no-fund
}

package() {
  cd "$pkgname-$_commit"
  local _dest="$pkgdir/usr/lib/$pkgname"
  install -d "$_dest"

  # Same file set electron-builder ships (package.json "build.files"); some are optional.
  cp -a main.js cli.js preload.cjs package.json src renderer node_modules "$_dest/"
  for f in finds.json sources.json plans.json waiting.json app-catalog.json; do
    [[ -f $f ]] && install -Dm644 "$f" "$_dest/$f"
  done
  install -d "$_dest/docs/releases"
  cp -a docs/releases/*.md "$_dest/docs/releases/" 2>/dev/null || true

  # Drop 7zip-bin binaries for other platforms/arches.
  local _7z="$_dest/node_modules/7zip-bin"
  if [[ -d $_7z ]]; then
    rm -rf "$_7z"/mac "$_7z"/win
    local _keep; [[ $CARCH == aarch64 ]] && _keep=arm64 || _keep=x64
    find "$_7z/linux" -mindepth 1 -maxdepth 1 -type d ! -name "$_keep" -exec rm -rf {} +
  fi

  install -Dm755 /dev/stdin "$pkgdir/usr/bin/$pkgname" <<END
#!/bin/sh
export DECOMP_SYSTEM_ELECTRON=1
export DECOMP_EXE=/usr/bin/$pkgname
exec /usr/bin/$_electron /usr/lib/$pkgname --ozone-platform-hint=auto "\$@"
END

  install -Dm644 build/icon.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/$pkgname.png"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/$pkgname.desktop" <<END
[Desktop Entry]
Name=Decomp Buddy
Comment=Set up fan PC ports and decompilations of your games
Exec=$pkgname %U
Icon=$pkgname
Type=Application
Categories=Game;
MimeType=x-scheme-handler/decompbuddy;
StartupWMClass=Decomp Buddy
END


}
