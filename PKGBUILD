# Maintainer: GaryScottMartin <gsm--3782cielo+Arch(at)martin-fam(dot)net>
# Contributor: darkelectron <darkelectron(at)mailfence.com>
# Contributor: Lukas Michel <lgm(dot)aur(at)outlook(dot)de
# Contributor: Uladzimir Panasiuk <v.s.panasyuk+AUR(at)gmail.com>
# Preserve Epson's upstream /opt installation hierarchy.
# The namcap ELF-path diagnostic is an accepted exception
# for this vendor-supplied binary package.
pkgname=epson-printer-utility
pkgver=1.2.3
pkgrel=2
_debrel=1
pkgdesc='Utility for monitoring Epson printer status, ink levels and errors'
arch=('x86_64')
url='https://download-center.epson.com/'

license=(
    'LicenseRef-Epson-Linux'
    'LicenseRef-AVASYS-Public-2008'
    'LGPL-2.0-or-later'
	)

options=('strip')
depends=('qt5-base'
         'glibc'
         'libcups'
         'libgcc'
         'libstdc++'
         'libusb')
install="$pkgname.install"

_module_uuid='03f784ec-c903-4727-a1d5-72b17c870976'

source_x86_64=(
	"https://download-center.epson.com/f/module/${_module_uuid}/${pkgname}_${pkgver}-${_debrel}_amd64.deb"
	'ecbd.service'
	'LICENSE'
	'AVASYSPL.en.txt'
	"$pkgname.install"
	"$pkgname.desktop"
	)

sha256sums_x86_64=('6b9e462d1b7764cf74dbbb9964f9dd9230f415a7be5c735133b5966157ecf86f'
                   '8cc99a3e68b3367f4a78c05b93fdbbdcded13302fac72daf20b5a0ec9c6c9d55'
                   'e1bb0ade3e05ab06adcdecc117d2243612419b2b959c46c70db08885a4670c9e'
                   'd9d156980047833ed7a5841b4fd92f6bed0146480748d8a595b8e6d0a2cd004c'
                   '41d8ac5e491eebd1b2cd6e6cf48ca9d5641dd28c3cf9885bb4263aec31fd03a0'
                   '6b1a03f8924c149e926d3071d111549f32c134a4fdebe00b3bfe4585e4b70e94')

# Epson's download-center CDN returns HTTP 403 for the default
# curl User-Agent. An abbreviated Firefox User-Agent permits
# unattended downloads without cookies or additional headers.
# Verified with Epson Printer Utility 1.2.3 (2026-12-01).
for _i in "${!DLAGENTS[@]}"; do
    if [[ ${DLAGENTS[_i]} == https::*curl* ]]; then
        DLAGENTS[_i]+=' --user-agent Firefox'
    fi
done
unset _i

prepare() {
	[ -d data ] && rm -rf data
	mkdir data
	cd data
	for datatar in ../data.tar.*; do
		echo "Unpacking $datatar"
		tar -xf $datatar
	done
}

package() {
	mkdir -p $pkgdir/opt/$pkgname
	cp -dr --no-preserve=ownership,mode $srcdir/data/opt/$pkgname/{lib,resource} $pkgdir/opt/$pkgname
	install -Dm 755 $srcdir/data/opt/$pkgname/bin/$pkgname $pkgdir/opt/$pkgname/bin/$pkgname
	install -Dm 755 $srcdir/data/usr/lib/epson-backend/ecbd $pkgdir/opt/$pkgname/lib/epson-backend/ecbd

	mkdir -p $pkgdir/usr/bin
	ln -s /opt/$pkgname/bin/$pkgname $pkgdir/usr/bin/$pkgname

	install -Dm644 $srcdir/ecbd.service $pkgdir/usr/lib/systemd/system/ecbd.service
	install -Dm644 $srcdir/$pkgname.desktop $pkgdir/usr/share/applications/$pkgname.desktop

	install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LicenseRef-Epson-Linux"

	install -Dm644 "${srcdir}/AVASYSPL.en.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LicenseRef-AVASYS-Public-2008"
}
