# Maintainer: NetExperts <support@netexperts.com.au>
pkgname=netexperts-support-bin
pkgver=1.5.6
pkgrel=1
pkgdesc="NetExperts Remote Support with automatic relay fallback and staff access enabled by default"
arch=('x86_64')
url="https://netexperts.com.au/source-code.html"
license=('AGPL-3.0-only')
depends=('gtk3' 'libxcb' 'xdg-utils' 'xdotool' 'libxfixes' 'alsa-lib'
         'libva' 'libpulse' 'gst-plugins-base-libs' 'libayatana-appindicator'
         'sudo' 'libxkbcommon-x11' 'libdrm' 'mesa' 'wayland' 'polkit' 'ttf-dejavu')
optdepends=('xdg-desktop-portal: Wayland screen capture'
            'gst-plugin-pipewire: Wayland screen capture')
provides=('netexperts-support')
conflicts=('netexperts-support' 'rustdesk' 'rustdesk-bin')
options=('!strip' '!debug')
install=netexperts-support.install
source=("https://netexperts.com.au/opensource/netexperts-support-advanced_${pkgver}-1_amd64.deb")
noextract=("netexperts-support-advanced_${pkgver}-1_amd64.deb")
sha256sums=('6a1f5744fcdec68525a98aae2cef69fa11a293d5bba527a7c42d35c37d692d20')

package() {
    local deb="netexperts-support-advanced_${pkgver}-1_amd64.deb"
    bsdtar -xOf "$srcdir/$deb" 'data.tar.*' | bsdtar -xp -C "$pkgdir" -f -
    test -f "$pkgdir/usr/lib/netexperts-support/libdrmtap.so.0" || return 1
    test -s "$pkgdir/source/netexperts-support-advanced/$pkgver/NetExpertsSupport-${pkgver}-linux-source.tar.gz" || return 1
}
