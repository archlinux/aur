# Maintainer: Valens.dev <info@valens.dev>
pkgname=shotivo-bin
pkgver=1.0.2
pkgrel=1
pkgdesc="Free screenshots. Free sharing. (precompiled)"
arch=('x86_64' 'aarch64')
url="https://shotivo.app"
license=('custom:proprietary')
depends=('gtk4' 'libadwaita' 'pipewire' 'xorg-xwayland' 'xdg-desktop-portal' 'xdg-desktop-portal-gtk')
optdepends=('wlroots: window capture on wlroots compositors via wlrctl'
            'kwin: window capture on KDE Plasma')
provides=('shotivo')
conflicts=('shotivo' 'shotivo-git')
options=('!strip' '!emptydirs')
backup=('etc/xdg/autostart/dev.valens.shotivo.desktop')

source_x86_64=("shotivo-${pkgver}-linux-x86_64.tar.gz::https://shotivo.app/downloads/releases/${pkgver}/linux/x86_64/shotivo-linux-x86_64.tar.gz")
source_aarch64=("shotivo-${pkgver}-linux-aarch64.tar.gz::https://shotivo.app/downloads/releases/${pkgver}/linux/aarch64/shotivo-linux-aarch64.tar.gz")
sha256sums_x86_64=('98f5d5afe024b90c14657d84ec4ef07686f8b90117f17d4e72cecf5125399811')
sha256sums_aarch64=('43a200c8924aad8dc958137e060b8dc1f0bdb9d7acb815bd0edb9bb1b925dae3')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
    cp -a "$srcdir/etc" "$pkgdir/"
    install -Dm0644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
