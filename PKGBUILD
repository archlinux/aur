# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Contributor: yesuu zhang <yesuu79@qq.com>
# Contributor: fkxxyz <fkxxyz@163.com>
pkgname=youdao-dict
pkgver=6.0.0
pkgrel=14
pkgdesc="YouDao Dictionary."
arch=('x86_64')
license=('LicenseRef-custom')
conflicts=("${pkgname}")
url="http://cidian.youdao.com/"
depends=(
	'sqlite'
	'python-dbus'
	'python-lxml'
	#'python-webob'
	'python-opengl'
	'python-gobject'
	'python-xlib'
	'python-requests'
	'gstreamer'
	#'python-pyquery'
	#'python-pyqt5-webkit'
	'gobject-introspection-runtime'
	#'python-cssselect'
	'python-pyxdg'
	'qt5-webkit'
	'qt5-quickcontrols'
	'qt5-graphicaleffects'
	'tesseract'
	#'tesseract-data-chi_sim'
	#'tesseract-data-eng'
	#'tesseract-data-chi_tra'
	'tesseract-data-osd'
	'wqy-microhei'
	'python-pillow'
	'gst-plugins-base'
	'qt6-declarative'
	'qt6-multimedia'
	'python-pyqt5-webkit'
)
source=(
	"${pkgname}-${pkgver}.deb::http://codown.youdao.com/cidian/linux/${pkgname}_${pkgver}-ubuntu-amd64.deb"
	"License.html::https://c.youdao.com/dict/law/youdaofanyi_pc_service.html"
	"${pkgname}.sh"
)
sha256sums=('e56f248c3caf7d0bff9f4f18780d9b258612b490c1c0f332335b8d15471e0dd2'
            'b90949b2497c744e424e29b68a023795e7927c91c064ce843d925f93e4e83071'
            '1f80647ba0fe8dafe38702207d90f5e6d709ef42eb76310e921abc6ad6da397d')
_install_icons() {
	local _s="${1:-$srcdir}" _n="${pkgname%-bin}" _i _e _z
	while IFS= read -r -d '' _i; do
		_e=${_i##*.}
		_z=scalable
		[[ $_e == png ]] && _z=$(od -An -tu4 --endian=big -j16 -N8 "$_i" | \
			awk '{print $1"x"$2}')
		[[ $_z =~ ^[0-9]+x[0-9]+$ ]] || _z=scalable
		install -Dm644 "$_i" "${pkgdir}/usr/share/icons/hicolor/$_z/apps/$_n.$_e"
	done < <(find "$_s" \( -path '*icons/hicolor/*' -o -path '*/share/pixmaps/*' \) \
		-type f \( -name '*.png' -o -name '*.svg' \) -print0 2>/dev/null)
}
prepare() {
	sed -i -e "
		s/@appname@/${pkgname}/g
		s/@runname@/main.py/g
	" "${srcdir}/${pkgname}.sh"
	bsdtar -xf "${srcdir}/data."*
	sed -i '290s/self.setX(x)/self.setX(int(x))/g;291s/self.setY(y)/self.setY(int(y))/g' "${srcdir}/usr/share/${pkgname}/app/plugins/youdao/window.py"
	sed -i '644s/self.move(x, y)/self.move(int(x), int(y))/g' "${srcdir}/usr/share/${pkgname}/dae/window.py"
	sed -i 's/getargspec/getfullargspec/g' "${srcdir}/usr/share/${pkgname}/app/plugins/${pkgname%-dict}/pyquery/pyquery.py"
	sed -i 's/import imp/import importlib/g;/imp.load_source/d' "${srcdir}/usr/share/${pkgname}/dae/plugins.py"
	sed -i -e "
		53i\        spec = importlib.util.spec_from_file_location(plugin_name, os.path.join(path, '__init__.py'))
		53i\        plugin = importlib.util.module_from_spec(spec)
		53i\        spec.loader.exec_module(plugin)
	" "${srcdir}/usr/share/${pkgname}/dae/plugins.py"
	sed -i "s/usr\/share/usr\/lib/g" "${srcdir}/usr/share/dbus-1/services/com.youdao.backend.service"
	sed -i "37s/     print/    print/" "${srcdir}/usr/share/${pkgname}/${pkgname}-backend.py"
	sed -i -e "
		/if not wmHelper.hasComposite:/d
		s/\            width = 0/\        width = 0/g
	" "${srcdir}/usr/share/${pkgname}/dae/shadowwindow.py"
}
package(){
	install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
	install -Dm755 -d "${pkgdir}/usr/lib"
	cp -a "${srcdir}/usr/share/${pkgname}" "${pkgdir}/usr/lib/"
	install -Dm644 "${srcdir}/etc/xdg/autostart/${pkgname}-autostart.desktop" -t "${pkgdir}/etc/xdg/autostart"
	install -Dm644 "${srcdir}/usr/share/applications/${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${srcdir}/usr/share/dbus-1/services/com.youdao.backend.service" -t "${pkgdir}/usr/share/dbus-1/services"
	_install_icons
	install -Dm644 "${srcdir}/License.html" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}