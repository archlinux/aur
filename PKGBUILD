# Maintainer: nadir <nad4reg at gmail.com>
#
# Builds Mayoi from its source at the v<version> tag, with the same -ldflags
# mygo build injects from mygo.json, so the app knows its name, version,
# identifier, URL schemes and file types as the official Linux builds do.
# The update feed flags are left out on purpose: a package updates with
# pacman, not the app's own updater.
#
# The source is the boussou/Mayoi fork's tag, not upstream's: the PHP plugin
# ships from the fork first. Point url and source back at sorrycc/Mayoi when
# upstream carries a release with it.
#
# To bump: set pkgver, run updpkgsums, re-check the libghostty-vt sums below
# against plugins/terminal/mygo-plugin.json of the mygo version go.mod pins,
# sync package() with mygo.json if its linux section changed, and regenerate
# .SRCINFO with: makepkg --printsrcinfo > .SRCINFO
pkgname=mayoi
pkgver=0.23.13
pkgrel=1
pkgdesc="A small, fast code editor written in Go with a native GPU-drawn UI (no webview, no Electron)"
arch=('x86_64' 'aarch64')
url="https://github.com/boussou/Mayoi"
license=('MIT')
depends=('gtk3' 'webkit2gtk-4.1' 'hicolor-icon-theme')
optdepends=('gtk-layer-shell: native Wayland layer-shell support')
makedepends=('go' 'jq')
install=$pkgname.install
source=("https://github.com/boussou/Mayoi/archive/refs/tags/v$pkgver.tar.gz")
# libghostty-vt, the terminal's emulator library, from the mygo release that
# the mygo version go.mod pins; its name and sums live in that module's
# plugins/terminal/mygo-plugin.json.
source_x86_64=("https://github.com/sorrycc/mygo/releases/download/libghostty-vt-9cd19b40de63/libghostty-vt-linux-amd64.so")
source_aarch64=("https://github.com/sorrycc/mygo/releases/download/libghostty-vt-9cd19b40de63/libghostty-vt-linux-arm64.so")
sha256sums=('3f9fbcfb331154dd901184316c20f410fe9425731eee245ff36fff65379b5001')
sha256sums_x86_64=('b03722253ca1664665954c0c30d2c2f9f0d431fb20742258a9295927fa00ec74')
sha256sums_aarch64=('95a991a78f200ddd4aae798c430f08d3122aedd991bdecdb190c4bbc66f446b4')

build() {
  cd "$srcdir/Mayoi-$pkgver"
  export CGO_ENABLED=0
  export GOCACHE="${GOCACHE:-$srcdir/gocache}"
  export GOMODCACHE="${GOMODCACHE:-$srcdir/gomodcache}"
  # The values below come from mygo.json and hold no spaces; mygo build's
  # own ldflags quote them, which these do not need.
  local ldflags="-X github.com/egoist/mygo.packageName=$(jq -r .name mygo.json)"
  ldflags+=" -X github.com/egoist/mygo.packageVersion=$(jq -r .version mygo.json)"
  ldflags+=" -X github.com/egoist/mygo.packageIdentifier=$(jq -r .identifier mygo.json)"
  ldflags+=" -X github.com/egoist/mygo.packageURLSchemes=$(jq -r '.urlSchemes | join(",")' mygo.json)"
  ldflags+=" -X github.com/egoist/mygo.packageFileExtensions=$(jq -r '[.fileAssociations[].ext[] | ascii_downcase] | join(",")' mygo.json)"
  ldflags+=" -X github.com/egoist/mygo.production=1"
  go build -trimpath -ldflags "$ldflags" -o mayoi ./cmd/mayoi
}

check() {
  cd "$srcdir/Mayoi-$pkgver"
  # The app's help, which needs no display and exits 0.
  ./mayoi --help > /dev/null
}

package() {
  cd "$srcdir/Mayoi-$pkgver"
  # The app finds libghostty-vt.so next to its executable, and
  # os.Executable resolves the symlink, so the binary and its library live
  # in /usr/lib/mayoi and /usr/bin/mayoi points at them. The library
  # release names its files with Go's architecture names.
  local libarch=$CARCH
  case $CARCH in
    x86_64) libarch=amd64 ;;
    aarch64) libarch=arm64 ;;
  esac
  install -Dm755 mayoi "$pkgdir/usr/lib/mayoi/mayoi"
  install -Dm755 "$srcdir/libghostty-vt-linux-$libarch.so" "$pkgdir/usr/lib/mayoi/libghostty-vt.so"
  install -dm755 "$pkgdir/usr/bin"
  ln -s /usr/lib/mayoi/mayoi "$pkgdir/usr/bin/mayoi"

  # The icon, where icon lookups find it: GTK3 skips hicolor icons whose
  # only size is 1024x1024 under a custom icon theme, while pixmaps is
  # searched at any size, as the mayoi-bin package of the binaries does.
  install -Dm644 resources/icon.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/mayoi.png"
  install -Dm644 resources/icon.png "$pkgdir/usr/share/pixmaps/mayoi.png"

  # The desktop file mygo build writes on Linux, from mygo.json's name,
  # linux section and file associations, with StartupWMClass so the window
  # manager groups it: GTK takes the WM_CLASS from the program's name.
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/mayoi.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Mayoi
Comment=A small, fast code editor
Exec=mayoi %U
Icon=mayoi
Categories=Development;TextEditor;
Terminal=false
MimeType=text/plain;text/markdown;application/json;application/xml;application/yaml;text/html;text/css;text/csv;text/javascript;x-scheme-handler/mayoi;
StartupWMClass=mayoi
EOF

  # The mayoi: URL scheme, so the desktop file's MimeType entry resolves.
  install -Dm644 /dev/stdin "$pkgdir/usr/share/mime/packages/mayoi.xml" <<'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<mime-info xmlns="http://www.freedesktop.org/standards/shared-mime-info">
  <mime-type type="x-scheme-handler/mayoi">
    <comment>Mayoi URL</comment>
  </mime-type>
</mime-info>
EOF

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
