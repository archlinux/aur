# Maintainer: metamacro <metamacro@tuta.com>
# Contributor: hendy643 <hendy643@hotmail.com>
# SPDX-License-Identifier: 0BSD
#
# Build instructions:
#
# The installer is behind NXP's login/license wall and cannot be fetched by makepkg.
#
# 1. Log in to nxp.com and open the URL in $url below
# 2. Download "Config Tools for i.MX, Linux DEB package" (BIN, version matching pkgver)
#    and accept the license terms
# 3. Place config-tools-for-imx-<pkgver>-1_amd64.deb.bin next to this PKGBUILD
#    (when using an AUR helper, place in e.g. ~/.cache/<aur-helper>/clone/config-tools-for-imx/)
# 4. makepkg -si

pkgname=config-tools-for-imx
pkgver=26.12
pkgrel=1
pkgdesc="NXP i.MX pin, DDR, SerDes, TEE and System Manager configuration tools"
arch=('x86_64')
url="https://www.nxp.com/design/design-center/software/development-software/config-tools-for-i-mx-applications-processors:CONFIG-TOOLS-IMX"
license=('LicenseRef-NXP-LA-OPT-NXP-Software-License')
depends=('glibc' 'libstdc++' 'libgcc' 'zlib' 'expat' 'freetype2' 'alsa-lib'
         'gtk3' 'glib2' 'libx11' 'libxext' 'libxi' 'libxrender' 'libxtst')
optdepends=('webkit2gtk-4.1: embedded browser views (documentation, online update site)')
install="${pkgname}.install"
options=('!strip' '!debug')

# NXP's Debian package revision, independent from pkgrel.
_debrel=1
_installdir="i.MX_CFG_${pkgver}"
_bin="${pkgname}-${pkgver}-${_debrel}_amd64.deb.bin"
_deb="${pkgname}-${pkgver}-${_debrel}_amd64.deb"

source=("local://${_bin}")
noextract=("${_bin}")
b2sums=('5ab0e54a648d573e2dd6b931f9367ba572b795a3b7ff76438f18d25cc68b9ce46770d1d651c10da08342c0ed639a59184feef88df6d5bd3573d72ef3ac177ea9')

prepare() {
	sh "${_bin}" --noexec --keep --nox11 --target "${srcdir}/extracted"

	mkdir -p deb
	bsdtar -xOf "extracted/${_deb}" 'data.tar.*' | bsdtar -x -C deb -f -
}

package() {
	cd deb

	install -d "${pkgdir}/opt/nxp"
	cp -a "opt/nxp/${_installdir}" "${pkgdir}/opt/nxp/"

	# Bundled SPSDK CLI shebangs still point at NXP's Jenkins build host (Not affecting GUI App)
	find "${pkgdir}/opt/nxp/${_installdir}/bin/python3/bin" -maxdepth 1 -type f \
		-exec sed -i "1s|^#!/home/build/jenkins/workspace/[^/]*/python3/bin/python|#!/opt/nxp/${_installdir}/bin/python3/bin/python|" {} +

	# Bundled Python only searches dist-packages
	ln -s site-packages "${pkgdir}/opt/nxp/${_installdir}/bin/python3/lib/python3.13/dist-packages"

	install -Dm644 "usr/share/applications/com.nxp.${pkgname}-${pkgver}.desktop" \
		-t "${pkgdir}/usr/share/applications/"

	# Debian ships these in /etc/udev/rules.d; Arch packages use /usr/lib/udev/rules.d
	install -Dm644 etc/udev/rules.d/85-config-tools.rules \
		-t "${pkgdir}/usr/lib/udev/rules.d/"

	install -Dm644 "${srcdir}/extracted/ProductLicense.txt" \
		"${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
