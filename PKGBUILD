pkgname=sshtm-desktop
pkgver=1.10.3
pkgrel=1
pkgdesc="Optional Fyne desktop client for SSH Tunnel Manager"
arch=('x86_64')
url="https://github.com/besrabasant/ssh-tunnel-manager"
license=('MIT')
depends=('sshtm' 'libglvnd' 'libx11' 'libxcursor' 'libxrandr' 'libxinerama' 'libxi' 'libxxf86vm' 'libxkbcommon' 'wayland')
makedepends=('go' 'git' 'make' 'pkgconf' 'wayland-protocols')
source=(
    "$pkgname-$pkgver.tar.gz::https://github.com/besrabasant/ssh-tunnel-manager/archive/refs/tags/v$pkgver.tar.gz"
    "sshtm.desktop"
    "com.besrabasant.sshtm.svg"
)
sha256sums=('SKIP' 'SKIP' 'SKIP')

build() {
    cd "${srcdir}/ssh-tunnel-manager-${pkgver}"
    go build -tags desktop -trimpath \
        -ldflags "-X github.com/besrabasant/ssh-tunnel-manager/config.AppVersion=${pkgver}" \
        -o sshtm-desktop ./cmd/sshtm-desktop
}

package() {
    local upstream_dir="${srcdir}/ssh-tunnel-manager-${pkgver}"
    install -Dm755 "${upstream_dir}/sshtm-desktop" "${pkgdir}/usr/bin/sshtm-desktop"
    install -Dm644 "${srcdir}/sshtm.desktop" "${pkgdir}/usr/share/applications/com.besrabasant.sshtm.desktop"
    install -Dm644 "${srcdir}/com.besrabasant.sshtm.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/com.besrabasant.sshtm.svg"
    install -Dm644 "${upstream_dir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
