# Maintainer: Aleksandr Makunin <al3xandermakunin at icloud dot com>

pkgname=purpleflow-bin
_pkgname=purpleflow
pkgver=0.17.0
pkgrel=1
pkgdesc="Desktop orchestrator that runs Claude Code and Codex through plan, implement, verify and review stages"
arch=('x86_64')
url="https://github.com/PurpleSchool/purpleflow"
license=('MIT')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'gcc-libs'
  'glibc'
  'gtk3'
  'libnotify'
  'libsecret'
  'libxss'
  'libxtst'
  'nss'
  'util-linux-libs'
  'xdg-utils'
)
optdepends=(
  'libayatana-appindicator: tray icon support'
  'claude-code: Claude Code agent backend'
  'openai-codex: Codex agent backend'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("$_pkgname-$pkgver.deb::$url/releases/download/$pkgver/PurpleFlow-$pkgver-amd64.deb"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/PurpleSchool/$_pkgname/$pkgver/LICENSE")
sha256sums=('4a3bcaaa054b287521757783583e4d3bc057b4e31cf2a9cfdbeb2b1821e9ca5e'
            '5c60d39c2712b48e0b5a9679d838a1ca126f0386e3f6390831ffb5d416c2faf8')
noextract=("$_pkgname-$pkgver.deb")

prepare() {
  mkdir -p "$srcdir/deb"
  bsdtar -xOf "$_pkgname-$pkgver.deb" data.tar.xz | bsdtar -xf - -C "$srcdir/deb"
}

package() {
  cd "$srcdir/deb"

  install -dm755 "$pkgdir/opt"
  cp -a opt/PurpleFlow "$pkgdir/opt/$_pkgname"

  # Updates are handled by pacman; without this marker electron-updater
  # stays inactive instead of trying to install a .deb via dpkg.
  rm -f "$pkgdir/opt/$_pkgname/resources/package-type"
  # AppArmor profile references /opt/PurpleFlow and is Ubuntu-specific.
  rm -f "$pkgdir/opt/$_pkgname/resources/apparmor-profile"
  # Drop prebuilt node-pty binaries for other platforms.
  rm -rf "$pkgdir/opt/$_pkgname/resources/app.asar.unpacked/node_modules/node-pty/prebuilds"

  # Arch kernels support unprivileged user namespaces; no SUID sandbox needed.
  chmod 0755 "$pkgdir/opt/$_pkgname/chrome-sandbox"

  install -dm755 "$pkgdir/usr/bin"
  ln -s "/opt/$_pkgname/$_pkgname" "$pkgdir/usr/bin/$_pkgname"

  install -Dm644 usr/share/applications/$_pkgname.desktop -t "$pkgdir/usr/share/applications"
  sed -i "s|^Exec=.*|Exec=$_pkgname %U|" "$pkgdir/usr/share/applications/$_pkgname.desktop"

  local size
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "usr/share/icons/hicolor/${size}x${size}/apps/$_pkgname.png" \
      -t "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps"
  done

  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  ln -s "/opt/$_pkgname/LICENSE.electron.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.electron.txt"
  ln -s "/opt/$_pkgname/LICENSES.chromium.html" "$pkgdir/usr/share/licenses/$pkgname/LICENSES.chromium.html"
}
