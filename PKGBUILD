# Maintainer: Gillwilljam <gillbilljam@gmail.com>
pkgname=quadrahq-bin 
_pkgname=Quadra
pkgver=0.55.1
pkgrel=1
epoch=
pkgdesc="Play macOS Roblox on Linux via Rosemary."
arch=("x86_64" "aarch64")
url="https://quadrahq.org" 
_repo=https://github.com/QuadraHQ/Quadra
license=('MIT')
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
sha512sums_x86_64=('329400e9bd53b27e57fdaac616cd7c6f6f6d0f66cda921ddc83588c74f614b7fb1b128408a0d6b8b18584845a8c81655372bd5881d982a0c87a7e31910a648d1')
sha512sums_aarch64=('e689a1f0d0213b2ffa3f2158eb87ef225f4214e23728fca44a3db07032dc5f4fd961902f3ad2256a21381d2bd2928aea626043e3f125721621125746a437d16e')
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
