# Maintainer: metamacro <metamacro@tuta.com>
# Contributor: Sean Anderson <seanga2@gmail.com>
# SPDX-License-Identifier: 0BSD
#
# Build instructionss:
#
# NXP's tarball is behind a login/license wall.
# Its open source part (BSD-3-Clause) is redistributed by Debian (no prebuilt binaries and PDFs)
# This builds from the Debian tarball and applies Debian's patch series.
#
# 1. makepkg -si (or use an AUR helper, i.e. <aur-helper> -S imx-code-signing-tool)

pkgname=imx-code-signing-tool
pkgver=4.0.1
pkgrel=1
pkgdesc="NXP Code Signing Tool (CST) for i.MX HABv4 and AHAB secure boot"
arch=('x86_64')
url="https://www.nxp.com/webapp/sps/download/license.jsp?colCode=IMX_CST_TOOL_NEW"
license=('BSD-3-Clause')
depends=('glibc' 'openssl' 'json-c' 'hidapi' 'bash')
makedepends=('cmake' 'perl')
optdepends=('pkcs11-provider: PKCS#11 provider for signing with keys in an HSM/token'
            'opensc: pkcs11-tool for the hsm_*.sh PKI scripts'
            'python: AHAB signature block parser'
            'mfgtools: udev rules for USB access to boards in serial download mode'
            'oqsprovider: ML-DSA and hybrid PQC signing (i.MX 95)')

# Debian's upstream version and package revision, independent from pkgver/pkgrel.
_debver="${pkgver}+dfsg"
_debrel=3
_debpool="https://deb.debian.org/debian/pool/main/i/${pkgname}"

source=("${_debpool}/${pkgname}_${_debver}.orig.tar.xz"
        "${_debpool}/${pkgname}_${_debver}-${_debrel}.debian.tar.xz"
        '0001-Load-oqsprovider-as-a-shared-OpenSSL-module.patch')
b2sums=('0ab50d00a3a79d5716c9e7d34a3b80d079c2d5527eea485981c3de269a3852e714e37f6ea793fe813d15cbc812f2e9babbbab87638dcc935d1bf2cdebe88a247'
        'f4b9c8fa395f52991e0a8708180bb43e504879fb1287b18f2d4660bd6a9d89e97e70a2433467df68c981959cbd4c9922373a64120c311c2ce1c75d8f354a984e'
        'ce45d5b5dabf8cbfc703c80334c455ef2ee24d42519dc3ce0cbede190aa6d74d7461686b2b1976c87d7260cebb8f2187bea2e00c116948fdd44f715db871ffb6')

prepare() {
	cd "${pkgname}-${_debver}"

	# Apply Debian's patch series, ignore options, comments or blanks
	local _patch
	while read -r _patch _; do
		case "${_patch}" in
			''|'#'*) continue ;;
		esac
		patch -Np1 -i "${srcdir}/debian/patches/${_patch}"
	done < "${srcdir}/debian/patches/series"

	# Upstream links oqsprovider and liboqs statically into the binaries.
	# Load oqsprovider as a shared OpenSSL module instead.
	patch -Np1 -i "${srcdir}/0001-Load-oqsprovider-as-a-shared-OpenSSL-module.patch"

	# Debian's PKI script patch falls back to Debian's install location for the OpenSSL configs
	sed -i "s|/usr/share/doc/${pkgname}/pki_scripts/ca|/usr/share/${pkgname}/pki_scripts/ca|" \
		src/scripts/{,hsm_}{add_key,ahab_pki_tree,hab4_pki_tree}.sh
}

build() {
	CFLAGS+=" -fmacro-prefix-map=${srcdir}/="

	# Upstream enables -Werror, don't let warnings from newer toolchains break the build
	cmake -B build -S "${pkgname}-${_debver}/src" \
		--compile-no-warning-as-error \
		-DCMAKE_BUILD_TYPE=None \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCST_INSTALL=OFF \
		-DCST_WITH_PKCS11=ON \
		-DCST_WITH_PQC=ON \
		-DBUILD_HAB_LOG_PARSER=ON \
		-DJSONC_INCLUDE_DIR=/usr/include
	cmake --build build

	# Man pages written by Debian
	local _pod
	for _pod in debian/*.pod; do
		/usr/bin/core_perl/pod2man -r "${pkgver}" -c "i.MX CST Documentation" "${_pod}" "${_pod%.pod}.1"
	done
}

package() {
	DESTDIR="${pkgdir}" cmake --install build

	install -Dm644 debian/*.1 -t "${pkgdir}/usr/share/man/man1/"
	ln -s hab4_pki_tree.1 "${pkgdir}/usr/share/man/man1/ahab_pki_tree.1"
	ln -s hab4_image_verifier.1 "${pkgdir}/usr/share/man/man1/ahab_image_verifier.1"

	local _share="${pkgdir}/usr/share/${pkgname}"
	install -d "${_share}/pki_scripts" "${pkgdir}/usr/share/doc/${pkgname}"
	cp -r build/scripts/{ca,keys/*.sh} "${_share}/pki_scripts/"

	cd "${pkgname}-${_debver}"
	cp -r src/tools/{ahab_signature_block_parser,hab_srktool_scripts} "${_share}/"
	rm "${_share}"/*/CMakeLists.txt

	cp -r examples Release_Notes.txt "${pkgdir}/usr/share/doc/${pkgname}/"
	install -Dm644 licenses/LICENSE.bsd3 "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
