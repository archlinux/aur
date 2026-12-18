# Maintainer: Fermín Olaiz <fermin@olaiz.net>

pkgname=inkscape-j-tech-photonics-laser-tool
pkgver=2.5.1
pkgrel=2
pkgdesc='Inkscape extension that generates gcode for laser cutters and plotting machines from SVG files'

url='https://github.com/JTechPhotonics/J-Tech-Photonics-Laser-Tool'
license=(MIT)
arch=(any)

depends=(
	inkscape
	python-lxml
	#python-svg-to-gcode-git
)

# LICENSE was added after the v2.5.1 tag, pin it to the commit that introduced it
_licensecommit=f3c636f4df7f2c0bf8db73b77ce077f9a761e85d
source=("https://github.com/JTechPhotonics/J-Tech-Photonics-Laser-Tool/releases/download/v$pkgver/laser.zip"
        "LICENSE-$_licensecommit::https://raw.githubusercontent.com/JTechPhotonics/J-Tech-Photonics-Laser-Tool/$_licensecommit/LICENSE")
sha256sums=('841b585a5bdc59b6c701a94e73b5f4a8b308cc2d266a8b01563189d93580b79f'
            '09f308cb8af0680e169febc5c6164ce62a8159d1381d2296c57aaa80090b36f0')

prepare() {
	# Drop macOS metadata and stale bytecode shipped in the release zip
	find laser \( -name '.DS_Store' -o -name '__pycache__' \) -prune -exec rm -rf {} +
}

package() {
	find laser -type f -exec install -Dm644 "{}" "${pkgdir}/usr/share/inkscape/extensions/{}" \;
	install -Dm644 "LICENSE-$_licensecommit" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
