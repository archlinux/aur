# Maintainer: Ağyüz <info at agyuz dot com>

pkgname=sofawave
pkgver=0.3.2
pkgrel=1
pkgdesc='IPTV player for your own Xtream Codes or M3U subscription (no content included)'
arch=('x86_64')
url='https://sofawave.agyuz.com'
license=('LicenseRef-Sofawave' 'LGPL-2.1-or-later' 'MIT')
depends=(
  'alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'fontconfig' 'glib2' 'glibc'
  'gtk3' 'hicolor-icon-theme' 'libcups' 'libdrm' 'libgcc' 'libglvnd' 'libpipewire'
  'libpulse' 'libsecret' 'libstdc++' 'libva' 'libx11' 'libxcb' 'libxcomposite'
  'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon' 'libxrandr' 'mesa' 'nspr' 'nss'
  'pango' 'systemd-libs' 'xdg-utils' 'zlib'
)
# Prebuilt binaries: stripping them breaks the bundled Electron.
options=('!strip' '!debug')
source=("$url/downloads/linux/$pkgname-$pkgver-amd64.deb"
        'LICENSE.sofawave')
noextract=("$pkgname-$pkgver-amd64.deb")
sha512sums=('6636e534a130c96683186053aa0e688ee32a654fb4eb49eda7e27f9d85666744df5f355e3c3841400ea00be820859fbe5de132a04a59c466e364ec83f3caaee9'
            '4c190e40e75f4602f45c0c036e73a4d7fc90f4b20c254078f5ec897f9938631fe4f06d37b15e7956d8cd7c61eda64edb5e572fdee2d56a9e9cff8d579f460018')

prepare() {
  bsdtar -xf "$pkgname-$pkgver-amd64.deb" data.tar.xz
}

package() {
  bsdtar -xf data.tar.xz -C "$pkgdir" --no-same-owner

  # Updates come from the AUR package: without this file the built-in updater stays off.
  rm "$pkgdir/opt/Sofawave/resources/package-type"
  # Only used by the Debian maintainer scripts.
  rm "$pkgdir/opt/Sofawave/resources/apparmor-profile"
  rm -r "$pkgdir/usr/share/doc"

  # Needed on kernels without unprivileged user namespaces (linux-hardened).
  chmod 4755 "$pkgdir/opt/Sofawave/chrome-sandbox"

  install -d "$pkgdir/usr/bin"
  ln -s /opt/Sofawave/sofawave "$pkgdir/usr/bin/sofawave"

  install -Dm644 LICENSE.sofawave "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  ln -s /opt/Sofawave/resources/licenses "$pkgdir/usr/share/licenses/$pkgname/third-party"
}
