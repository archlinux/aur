# Maintainer: Glax its@glax.dev
pkgname=eyetrackvr-bin
pkgver=3.1.0
pkgrel=1
pkgdesc="Free and Affordable, Virtual Reality Eye Tracking Platform."
arch=('x86_64')
url="https://github.com/EyeTrackVR/EyeTrackVR"
license=('LicenseRef-Babble Software Distribution License 1.0')
depends=('eigen' 'python')
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/EyeTrackApp-${pkgver}/EyeTrackVR-${pkgver}-linux-x86_64.tar.gz"
"EyeTrackVR.desktop")
sha256sums=("096798306263642103706800b11366c2d1cc8a5e73f06737e75dea19212c3e79"
"da500d0c0f181b676a642b75a5ad837d04146befb12e50c6bea525fc75909185")
provides=("eyetrackvr" "etvr")
conflicts=("eyetrackvr")

package() {
	INSTALLDIR="${pkgdir}/opt/eyetrackvr"
	EXTRACTED="EyeTrackVR-${pkgver}"

	# Copy files
	install -D "${srcdir}/${EXTRACTED}/eyetrackvr" "${INSTALLDIR}/eyetrackvr"
	cp -r "${srcdir}/${EXTRACTED}/_internal" "${INSTALLDIR}"

	# Add .desktop entry
	install -D "${srcdir}/EyeTrackVR.desktop" "${pkgdir}/usr/share/applications/EyeTrackVR.desktop"

	# Update .desktop entry
	# command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database || true

	# Create logs dir
	install -dm777 "${INSTALLDIR}/logs"
}
