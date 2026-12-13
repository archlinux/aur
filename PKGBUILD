# Maintainer: Gillwilljam <gillbilljam@gmail.com>
pkgname=quadrahq-bin 
_pkgname=Quadra
pkgver=0.54.0
pkgrel=1
epoch=
pkgdesc="Play macOS Roblox on Linux via Rosemary."
arch=("x86_64")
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
source=("$pkgname-$pkgver.tar.gz::${_repo}/releases/download/v$pkgver/$_pkgname-v${pkgver}-x86_64.tar.gz")
noextract=()
sha512sums=('b4271a3897894bdd045fd1c3c49c89fcf37585ce928bc51117b96d80e7c2686e3fe4f4473badbea387387c4f087528b9dd335735279642fde5c7d03b485fbdbb')


package() {
	cd "${srcdir}/$_pkgname-x86_64/"  
	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE" 
	install -Dm755 "bin/quadra" "$pkgdir/usr/bin/quadra"  

	cd "share/" 

	install -Dm644 "applications/org.quadrahq.Quadra.desktop" "$pkgdir/usr/share/applications/org.quadrahq.Quadra.desktop"

	cd "icons/hicolor" 

	for size in 16x16 24x24 32x32 48x48 64x64 128x128 256x256 512x512; do
        if [[ -f "icons/${size}/apps/org.quadrahq.$_pkgname.png" ]]; then
            install -Dm644 "icons/${size}/apps/org.quadrahq.$_pkgname.png" \
                "$pkgdir/usr/share/icons/hicolor/${size}/apps/org.quadrahq.$_pkgname.png"
        fi
    done

}
