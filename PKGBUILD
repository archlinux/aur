# Maintainer: Gillwilljam <gillbilljam@gmail.com>
pkgname=quadrahq-bin 
_pkgname=Quadra
pkgver=0.55.0
pkgrel=1
epoch=
pkgdesc="Play macOS Roblox on Linux via Rosemary."
arch=("x86_64" "aarch64")
url="https://quadrahq.org" 
_repo=https://github.com/QuadraHQ/Quadra
license=('GPL-3.0-only')
depends=("cairo" "gtk4" "glib2" "pango" "libadwaita" "shared-mime-info")
makedepends=()
checkdepends=()
optdepends=('mangohud: performance overlay' 
			'vulkan-driver: Vulkan driver for the Vulkan renderer' 
			'pipewire-audio: for Pipewire audio playback')
provides=("quadrahq" "ciderhq" "macoblox")
conflicts=("quadra")
replaces=('ciderhq-git' 'macoblox-git')
backup=()
options=()
source_x86_64=("$pkgname-$pkgver.tar.gz::${_repo}/releases/download/v$pkgver/$_pkgname-v${pkgver}-x86_64.tar.gz")
source_aarch64=("$pkgname-$pkgver.tar.gz::${_repo}/releases/download/v$pkgver/$_pkgname-v${pkgver}-aarch64.tar.gz")
noextract=()
sha512sums_x86_64=('995d9e4c01df1d896924c02d5a4009b8c4794e2e4981eebe2f25657d50de2ed823d2f5a5f60905aa7b02b3fd9fbb3d400e021a96769b1449e1b8763f0259aa9d')
sha512sums_aarch64=('508b8a70c16d90d8e1d2553b35b14a537120a70ddb1c94cdbbcbcadc45708e4cf4c1aa3147b03dc0880915f059cbedee8e10cbaec93ebc66da986f43a88d5804')

package() {
	cd "${srcdir}/$_pkgname-${CARCH}/"  
	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE" 
	install -Dm755 "bin/quadra" "$pkgdir/usr/bin/quadra"  

	cd "share/" 

	install -Dm644 "applications/org.quadrahq.Quadra.desktop" "$pkgdir/usr/share/applications/org.quadrahq.Quadra.desktop"

	cd "icons/hicolor" 

	for size in 16x16 24x24 32x32 48x48 64x64 128x128 256x256 512x512; do
            install -Dm644 "${size}/apps/org.quadrahq.$_pkgname.png" \
                "$pkgdir/usr/share/icons/hicolor/${size}/apps/org.quadrahq.$_pkgname.png"
    	done

}
