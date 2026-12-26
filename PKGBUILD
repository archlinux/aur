# Maintainer: agony <27015 at riseup dot net>
# Contributor: Mark Wagie <mark dot wagie at proton dot me>
# Contributor: PandaDEV <contact@pandadev.net>
pkgname=wireguard-gui-bin
pkgver=0.1.13
pkgrel=2
pkgdesc="A WireGuard client GUI for Linux built with Tauri"
arch=('x86_64' 'aarch64')
url="https://github.com/0xle0ne/wireguard-gui"
license=('Apache-2.0 OR MIT')
depends=(
  'bash'
  'cairo'
  'coreutils'
  'dbus'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'grep'
  'gtk3'
  'hicolor-icon-theme'
  'iproute2'
  'libayatana-appindicator'
  'libgcc'
  'libsoup3'
  'openresolv'
  'polkit'
  'webkit2gtk-4.1'
  'wireguard-tools'
)
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
source=("LICENSE-MIT-$pkgver::https://raw.githubusercontent.com/0xle0ne/wireguard-gui/refs/tags/$pkgver-stable/LICENSE-MIT"
        "wireguard-gui.desktop")
source_x86_64=("$url/releases/download/$pkgver-stable/${pkgname%-bin}_${pkgver}_amd64.deb")
source_aarch64=("$url/releases/download/$pkgver-stable/${pkgname%-bin}_${pkgver}_arm64.deb")
sha256sums=('e532a576385a259c2baac5188fcdd4026d004876ad55d3274f88c53fe942556a'
            'a649764a630f65bf44848f99913fa9210c9606086ad3cea7e45e885b73232926')
sha256sums_x86_64=('0a68213b6d8606949d6266f1c9cef5b0665a59b964a12469dc9c2dd5a65a4528')
sha256sums_aarch64=('f6ead04dc428de66ce4d07e00c08faa380b0536a5fe0c7268347882150854fed')

package() {
  bsdtar -xf data.tar.gz -C "$pkgdir/"
  install -Dm644 wireguard-gui.desktop "$pkgdir/usr/share/applications/wireguard-gui.desktop"
  install -Dm644 "LICENSE-MIT-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
}
