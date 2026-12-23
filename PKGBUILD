# Maintainer: fecet <xiezej@gmail.com>
pkgname=worklink
pkgver=4.3.4
_build=2285
_commit=b1ad47
_dir=0c4716781a51fc8bb3b46a2aef0bbc89
pkgrel=1
pkgdesc="招商随行"
arch=('x86_64')
url="https://www.cm-worklink.com"
license=('custom')
depends=('desktop-file-utils' 'gtk3' 'hicolor-icon-theme' 'libnotify' 'libsecret' 'libxss' 'libxtst' 'nss' 'util-linux-libs')
optdepends=('libappindicator-gtk3')
options=('!strip' '!emptydirs')
install=${pkgname}.install
source=("https://cos-dl-cdn.cm-worklink.com/cos-download/v2/dopf/appstore-public-bucket/${_dir}/${pkgname}_${pkgver}-${_build}-${_commit}_linux-all-amd64.deb"
        "${pkgname}.sh")
sha512sums=('3aaa5335c7fb21334763c279f4335edaaf732dfe0eaf9a2ab6a552dafa6b894ce6bcc58766e3098963762da27d3794245ce522ab54f091429047b76d2c45e37b'
            '5ee7f1c4c18ff3f2600293746a1f0c321974f3b5769ca6dcfc28a3cf282997c800d8867b5fd97e57a18cd3a7724ba892a1874193f66028803f03e5bf4f2a7ff0')

package(){
	# Extract package data
	tar -xJ -f data.tar.xz -C "${pkgdir}"

	install -D -m644 "${pkgdir}/opt/招商随行/resources/app.asar.unpacked/node_modules/@worklink/node-wemeet/lib/binding/napi-v8-linux-x64/Release/raw/ytface_license" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

	# Wrapper that injects IME env vars and forces XWayland for fcitx5 support
	install -D -m755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"

	# Route .desktop launches through the wrapper too
	sed -i 's|"/opt/招商随行/worklink"|/usr/bin/worklink|' \
		"${pkgdir}/usr/share/applications/${pkgname}.desktop"
}
