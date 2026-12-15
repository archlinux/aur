# Maintainer: Finn Künstner <finn dot kuenstner at gmail dot com>

pkgname=geforcenow
pkgver=2.0.91.121
pkgrel=1
pkgdesc="NVIDIA's official client for the GeForce NOW cloud gaming service"
arch=('x86_64')
url='https://www.nvidia.com/en-us/geforce-now/'
license=('LicenseRef-NVIDIA-GeForce-NOW')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'bash'
  'cairo'
  'coreutils'
  'dbus'
  'expat'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libatomic'
  'libcups'
  'libdrm'
  'libgcc'
  'libglvnd'
  'libpulse'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxi'
  'libxkbcommon'
  'libxrandr'
  'libxtst'
  'mesa'
  'nspr'
  'nss'
  'pango'
  'systemd-libs'
  'vulkan-driver'
  'vulkan-icd-loader'
  'wayland'
  'xdg-utils'
  'xorg-xrandr'
  'zlib'
)
makedepends=('ostree')
options=('!debug' '!strip')
_commit=2d6980eccd345013b51cd833f377f02f5f86e8408639fd0c50db33c96989d913
_flatpak=https://international.download.nvidia.com/GFNLinux/flatpak
source=("$pkgname-$pkgver.gpg::$_flatpak/pub.gpg"
        "$pkgname.sh")
sha256sums=('cf7cf9ed7e31c01c92def9f39e64d3a5884aa82f526ced813e2b1d590c42ce57'
            '90ec14ed8a89f36d42db8f9fc4b95223504b41311fe1985eddffc17e15aa50ee')

prepare() {
  ostree init --repo=repo --mode=bare-user-only
  ostree remote add --repo=repo --force --gpg-import="$pkgname-$pkgver.gpg" \
    "$pkgname" "$_flatpak/geforcenow_repo"
  ostree pull --repo=repo "$pkgname" "$_commit"

  rm -rf app
  ostree checkout --repo=repo --user-mode "$_commit" app
}

package() {
  cd app/files

  install -d "$pkgdir/opt/$pkgname/lib"
  cp -r cef mall nvc nvtelemetry "$pkgdir/opt/$pkgname/"
  ln -s ../cef/libBifrost2.so "$pkgdir/opt/$pkgname/lib/"

  install -Dm755 "$srcdir/$pkgname.sh" "$pkgdir/usr/bin/$pkgname"
  ln -s "$pkgname" "$pkgdir/usr/bin/GeForceNOW"
  cp -r share "$pkgdir/usr/"
  sed -i '$a StartupWMClass=GeForceNOW' "$pkgdir/usr/share/applications/com.nvidia.geforcenow.desktop"

  install -Dm644 mall/3rdpartylicenses.txt -t "$pkgdir/usr/share/licenses/$pkgname"
  echo "Proprietary, see ${url}terms-of-use/" |
    install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
