# Maintainer: simonlinuxcraft <simonlinuxcraft at pm dot me>
pkgname=ludonix-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="Run Windows programs and games on Linux"
arch=('x86_64')
url="https://github.com/simonlinuxcraft/ludonix"
license=('LicenseRef-Ludonix')
depends=('webkit2gtk-4.1' 'gtk3' 'libsoup3' 'glib2' 'cairo' 'gdk-pixbuf2' 'dbus' 'glibc' 'gcc-libs'
         '7zip' 'python' 'cabextract' 'unzip' 'wget' 'desktop-file-utils' 'udisks2' 'bubblewrap'
         'xdg-utils' 'libnotify' 'hicolor-icon-theme')
optdepends=('flatpak: install console emulators from Flathub'
            'gamemode: performance mode while games run'
            'steam-devices: controller access for Windows games (multilib)'
            'lib32-glibc: programs that need .NET Framework 4 (multilib)'
            'polkit: allow controller access from the app')
provides=('ludonix')
conflicts=('ludonix')
options=('!debug')
source=("ludonix_${pkgver}_amd64.deb::https://simonlinuxcraft.github.io/ludonix/apt/ludonix_${pkgver}_amd64.deb")
noextract=("ludonix_${pkgver}_amd64.deb")
sha256sums=('a4fd677eefb3c01d360f82713ab7380b828e540d204d552fce6d416e1ad373ef')

package() {
  bsdtar -xOf "ludonix_${pkgver}_amd64.deb" 'data.tar.*' | bsdtar -xf - -C "$pkgdir" \
    --exclude 'etc/apt' --exclude 'usr/share/keyrings' --exclude 'etc/apparmor.d' \
    --exclude 'usr/lib/ludonix/update' --exclude 'usr/bin/exe-runner'
  printf 'aur\n' > "$pkgdir/usr/share/ludonix/channel"
  install -Dm644 "$pkgdir/usr/share/doc/ludonix/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
