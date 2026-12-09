# Maintainer: Kcocoa <kamforzn2@proton.me>

pkgname=percho-bin
_pkgname=percho
pkgver=0.7.10
pkgrel=1
pkgdesc="Desktop GUI for the Pi coding agent (prebuilt Electron app)"
arch=('x86_64')
url="https://github.com/Jaxton07/percho"
license=('MIT')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'glibc' 'gtk3'
         'libcups' 'libgcc' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext'
         'libxfixes' 'libxkbcommon' 'libxrandr' 'mesa' 'nspr' 'nss' 'pango'
         'systemd-libs')
optdepends=('ripgrep: used by the agent instead of a downloaded copy'
            'fd: used by the agent instead of a downloaded copy')
provides=("$_pkgname")
conflicts=("$_pkgname")
# Upstream ships prebuilt Electron binaries: no stripping, no debug package.
options=('!strip' '!debug')
source=(
  "LICENSE-$pkgver::https://raw.githubusercontent.com/Jaxton07/percho/v$pkgver/LICENSE"
)
source_x86_64=(
  "$pkgname-$pkgver.AppImage::$url/releases/download/v$pkgver/percho-linux-$CARCH.AppImage"
)
noextract=("$pkgname-$pkgver.AppImage")
sha256sums=('27e29ff5583c46bfba33748632fb4024427f7fa3783aeb728fc628caa002d2bd')
sha256sums_x86_64=('c91dc16137fe34ddc31cb71a4ab45f0d19d107d817fdf01af37a4772bf5f3aa3')

prepare() {
  rm -rf squashfs-root
  chmod +x "$pkgname-$pkgver.AppImage"
  "./$pkgname-$pkgver.AppImage" --appimage-extract >/dev/null

  # The AppImage entry runs "AppRun --no-sandbox"; the installed app needs neither.
  sed -i -e 's|^Exec=.*|Exec=percho %U|' -e '/^X-AppImage-/d' \
    squashfs-root/percho.desktop
}

package() {
  cd squashfs-root

  install -Dm644 percho.desktop \
    "$pkgdir/usr/share/applications/percho.desktop"
  # hicolor has no 1024x1024 directory, the only size upstream ships.
  install -Dm644 usr/share/icons/hicolor/1024x1024/apps/percho.png \
    "$pkgdir/usr/share/pixmaps/percho.png"
  install -Dm644 "$srcdir/LICENSE-$pkgver" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  install -d "$pkgdir/usr/lib/$_pkgname" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership . "$pkgdir/usr/lib/$_pkgname"
  # usr/ holds AppImage-only copies of system libraries (libnotify, libappindicator, ...).
  rm -rf "$pkgdir/usr/lib/$_pkgname"/{AppRun,.DirIcon,usr,percho.desktop,percho.png}
  # The extracted AppImage tree is owner-only (0700 directories).
  chmod -R u=rwX,go=rX "$pkgdir/usr/lib/$_pkgname"
  ln -s "/usr/lib/$_pkgname/percho" "$pkgdir/usr/bin/percho"
}
