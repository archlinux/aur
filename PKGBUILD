# Maintainer: zephyrdrh <zephyrdrh at gmx dot de>
# Contributor: Yonggang Li <gnaggnoyil@gmail.com>
# Contributor: Efe Çetin <efectn@protonmail.com>

pkgbase=grub-theme-minegrub
pkgname=(
	grub-theme-minegrub
	minegrub-theme-update-service
	minegrub-theme-backgrounds)
pkgver=4.0.0
pkgrel=1
pkgdesc="The minegrub theme and related utilities"
arch=('any')
url="https://github.com/Lxtharia/minegrub-theme"
license=('MIT')
#depends=('grub')
source=(
	"${pkgbase}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz"
	"0001-fix_update_theme_script_path.patch"
	"0002-fix_cachedir_path.patch"
	"0003-fix_version_mismatch.patch"
)
sha256sums=('f93c3373ff4ad1d9caa5bc450df58c1f8d58f8aeed1293ea3687e0c7a16ee485'
            '45739b6d506d0c57fc66f291bcd951c0de8103c3c7eeeb0c39b1875761f14e66'
            '695c88c58200f85e69a4f01b2b1e5388403f3b05e5b545490c779fc383b8bdf9'
            '7498414e6d5a19bca760e3fc415ac1752efe83d48b1ed46f7a4c547cb5d621fe')

prepare() {
	cd "${srcdir}"
	mv "minegrub-theme-${pkgver}" "$pkgbase-$pkgver"
	cd "${pkgbase}-${pkgver}"
	patch -i "${srcdir}/0001-fix_update_theme_script_path.patch" -p1
	patch -i "${srcdir}/0002-fix_cachedir_path.patch" -p1
	patch -i "${srcdir}/0003-fix_version_mismatch.patch" -p1
	mv background_options backgrounds
}

package_grub-theme-minegrub() {
	pkgdesc="A Grub Theme in the style of Minecraft!"
	depends=('grub')
	optdepends=(
		'minegrub-theme-update-service: for automatic theme update'
	)

	cd "${srcdir}/${pkgbase}-${pkgver}"
	find minegrub -type f -exec install -Dm 644 "{}" "$pkgdir/usr/share/grub/themes/{}" \;
	rm -f "${pkgdir}/usr/share/grub/themes/minegrub/update_theme.py"
	rm -f "${pkgdir}/usr/share/grub/themes/minegrub/update_theme.py.orig"

	install -Dpm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

package_minegrub-theme-update-service() {
	pkgdesc='A systemd service that automatically updates the minegrub theme'
	depends=(
		'grub-theme-minegrub'
		'systemd'
		'python-pillow'
		'fastfetch'
	)
	optdepends=(
		'minegrub-theme-backgrounds: backgrounds to automatically switch between'
	)
	conflicts=('grub-theme-minegrub-git')

	cd "${srcdir}/${pkgbase}-${pkgver}"
	install -Dpm644 "minegrub/update_theme.py" -t "${pkgdir}/usr/share/grub/themes/minegrub"
	install -Dpm644 "minegrub-update.service" -t "${pkgdir}/usr/lib/systemd/system"

	install -Dpm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

package_minegrub-theme-backgrounds() {
	pkgdesc='Various backgrounds for the minegrub theme'
	depends=(
		'grub-theme-minegrub'
	)
	conflicts=('grub-theme-minegrub-git')

	cd "${srcdir}/${pkgbase}-${pkgver}"
	find backgrounds -type f -exec install -Dm 644 "{}" "$pkgdir/usr/share/grub/themes/minegrub/{}" \;
	find button_options -type f -exec install -Dm 644 "{}" "$pkgdir/usr/share/grub/themes/minegrub/{}" \;
}
