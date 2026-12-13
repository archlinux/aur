# Maintainer: Ayushmaan Padhi <padhiayushmaan@gmail.com>
# Co-maintainer: HurricanePootis <hurricanepootis@protonmail.com>

pkgname=cloudflare-mesh-bin
pkgver=2026.9.3927
pkgrel=1
pkgdesc="Cloudflare WARP Client without the graphical interface"
arch=('x86_64')
url="https://developers.cloudflare.com/warp-client"
license=('LicenseRef-Unknown')
install=${pkgname}.install
depends=('glibc' 'tpm2-tss' 'libgcc' 'nss' 'dbus' 'nftables' 'libstdc++')
provides=('cloudflare-mesh-bin' 'cloudflare-mesh' 'cloudflare-warp-bin' 'cloudflare-warp')
conflicts=('cloudflare-mesh-bin' 'cloudflare-mesh' 'cloudflare-warp-bin' 'cloudflare-warp')
source=("https://pkg.cloudflareclient.com/pool/trixie/main/c/cloudflare-mesh/cloudflare-mesh_${pkgver}.0_amd64.deb")
#Debian Package Index: https://pkg.cloudflareclient.com/dists/trixie/main/binary-amd64/Packages
sha256sums=('0f3a9699190d48df2e65825c24883ec533a503bbc1fe978c64dd33215b3069dd')

prepare() {
    bsdtar -xzf data.tar.gz -C "$srcdir"
}

package() {
    install -Dm755 bin/warp-cli "$pkgdir/usr/bin/warp-cli"
    install -Dm755 bin/warp-svc "$pkgdir/usr/bin/warp-svc"
    install -Dm644 lib/systemd/system/warp-svc.service "$pkgdir/usr/lib/systemd/system/warp-svc.service"
    sed -i 's|^ExecStart=/bin/warp-svc|ExecStart=/usr/bin/warp-svc|' "$pkgdir/usr/lib/systemd/system/warp-svc.service"
}