# Maintainer: logan_reed <liulingzhang.work@icloud.com>
# Maintainer: Purofle <purofle@gmail.com>
# Contributor: Integral <integral@member.fsf.org>
# Contributor: SDCOM-0415
# Contributor: Kevin Li <qingtian805>

_pkgname=linuxqq
pkgname=linuxqq-nt
install=linuxqq-nt.install
pkgver=3.2.36_55173
pkgrel=1
epoch=6
pkgdesc="New Linux QQ based on Electron"
arch=('x86_64' 'aarch64' 'loong64')
url="https://im.qq.com/${_pkgname}"
license=('LicenseRef-QQ')
conflicts=('linuxqq-nt-bwrap' 'linuxqq')
provides=("linuxqq=$pkgver")
depends=('nss' 'alsa-lib' 'gtk3' 'at-spi2-core' 'pulse-native-provider')
makedepends=('python')
optdepends=('libappindicator-gtk3: System tray support'
            'gjs: Screen sharing support')
source=("${_pkgname}.sh" "linuxqq-get-url.sh")
source_x86_64=("https://qqdl.gtimg.cn/qqfile/QQNTV2/9.9.38/release/94678ac2/QQ_3.2.36_261202_amd64_01.deb")
source_aarch64=("https://qqdl.gtimg.cn/qqfile/QQNTV2/9.9.38/release/94678ac2/QQ_3.2.36_261202_arm64_01.deb")
source_loong64=("https://qqdl.gtimg.cn/qqfile/QQNTV2/9.9.38/release/94678ac2/QQ_3.2.36_261202_loongarch64_01.deb")
b2sums=('714b68e91bdb5a24b5d92e9dd94490b32e0fb136de840fc87331f91ec5517db491c49dcf3f376083f4be79ed9da8795f60c0de34fb95ea868ae6130004b02991'
         '39616ffff3e8a9466f4920efeff846609860337ff013f025e961ec0a90e0a7618ebc3cc29260294566507192fbbea988317f7f20753c5215d99b354f2feb46a7')
b2sums_x86_64=('fee15867ecf6df905bd029e827658f55d0e4841fc44facbe071d37d7afa305ea925b87f64bc447c21adf7b6e580e06d753877566ee29fca6f311d8296bb7abfd')
b2sums_aarch64=('10aa4b08db9ec5c5d57ad95d3b3921a9db07d02d709293f67ff5b16f5ec228984cd1cecbe231e4a54bbae19be346b90ee08fb8fe2455f377079c1593e5a9f42b')
b2sums_loong64=('a3cd2f546f7951384e008d33b7664969ff63b753019946ecbff74394047d1011cf06d25336d7e39961d0496d2012bfed533e9bf033965a9b82970d4ff814efd1')
options=('!strip' '!debug')

export _linuxqq_dlagent_script="${startdir}/linuxqq-get-url.sh"
# makepkg 按 ASCII 空格而非 shell 语法拆词；\t 将 -c 程序保留为一个参数。
DLAGENTS=($'https::/usr/bin/bash -c exec\t/usr/bin/bash\t"$_linuxqq_dlagent_script"\t"$@" linuxqq-dlagent --dlagent %u %o')

package() {
	bsdtar -xf data.tar.xz -C "${pkgdir}/"

	# Launcher
	install -Dm755 "${_pkgname}.sh" "${pkgdir}/usr/bin/${_pkgname}"

	# Desktop entry fixes
	sed -i 's|Exec=/opt/QQ/qq|Exec=linuxqq|' "${pkgdir}/usr/share/applications/qq.desktop"
	sed -i 's|Icon=/usr/share/icons/hicolor/512x512/apps/qq.png|Icon=qq|' "${pkgdir}/usr/share/applications/qq.desktop"

	# License
	install -Dm644 "${pkgdir}/opt/QQ/LICENSE.electron.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
	install -Dm644 "${pkgdir}/opt/QQ/LICENSES.chromium.html" -t "${pkgdir}/usr/share/licenses/${pkgname}/"

	# SUID sandbox
	chmod 4755 "${pkgdir}/opt/QQ/chrome-sandbox"

	# Remove macOS files
	rm -fv "${pkgdir}/opt/QQ/resources/app/"*.dylib
}
