# Maintainer: Yorukai <33402703+yorukai@users.noreply.github.com>

_pkgname=rmdv

pkgname="${_pkgname}-bin"
pkgver=0.12.0
pkgrel=1
pkgdesc="Native Rust markdown viewer with Mermaid, Graphviz DOT and LaTeX math support (upstream binary)"
arch=('x86_64')
url="https://github.com/minchenlee/rmdv"
license=('MIT')
depends=('gcc-libs' 'glibc')
optdepends=(
    'libxkbcommon: keyboard handling'
    'libxkbcommon-x11: keyboard handling on X11'
    'wayland: Wayland support'
    'libx11: X11 support'
    'libxcursor: X11 cursor support'
    'libxi: X11 input support'
    'mesa: OpenGL/EGL rendering'
    'vulkan-icd-loader: Vulkan rendering'
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')

_appimage="${_pkgname}-v${pkgver}-x86_64.AppImage"
source=("${_appimage}::${url}/releases/download/v${pkgver}/${_appimage}"
        "${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/minchenlee/rmdv/v${pkgver}/LICENSE")
noextract=("${_appimage}")
sha256sums=('b8583944de30832b43594794447c9edf11e3f65965abb8606b616f520ba6e5a4'
            '7fe6ffdbd8d4695665ad4e3d9eaae22cf49bf362a4e4f904d13c610a0c22c4a4')

prepare() {
    chmod +x "${_appimage}"
    ./"${_appimage}" --appimage-extract >/dev/null
}

package() {
    cd "${srcdir}/squashfs-root"

    # libpdfium.so is dlopen'd from the directory of the executable
    install -Dm755 usr/bin/rmdv "${pkgdir}/usr/lib/${_pkgname}/rmdv"
    install -Dm755 usr/bin/libpdfium.so "${pkgdir}/usr/lib/${_pkgname}/libpdfium.so"
    install -dm755 "${pkgdir}/usr/bin"
    ln -s "/usr/lib/${_pkgname}/rmdv" "${pkgdir}/usr/bin/rmdv"

    install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/${_pkgname}.desktop" <<-'DESKTOP'
	[Desktop Entry]
	Name=rmdv
	Comment=Lightweight beautiful markdown viewer
	Exec=rmdv %F
	Icon=rmdv
	Type=Application
	Categories=Utility;Viewer;
	MimeType=text/markdown;text/x-markdown;
	Terminal=false
	DESKTOP

    install -Dm644 rmdv.png "${pkgdir}/usr/share/pixmaps/${_pkgname}.png"
    install -Dm644 "${srcdir}/${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
