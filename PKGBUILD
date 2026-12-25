# Maintainer: Akari Tsuyukusa <akkun11.open@gmail.com>

pkgname=meltype-chimera-git
pkgver=r6153.cd2f0a2c
pkgrel=3
pkgdesc='A Japanese input method forked from Meltype'
arch=('x86_64' 'aarch64')
url='https://github.com/akku1139/Meltype-Chimera'
license=('GPL-3.0-or-later')
# NativeAOT and Mozc (libgcc, libstdc++)
# fontconfig: Setting app (Avalonia)
depends=('glibc' 'libgcc' 'libstdc++' 'zlib' 'icu' 'python' 'python-gobject' 'fontconfig'
         'libx11' 'libice' 'libsm' 'libxcursor' 'libxext' 'libxfixes' 'libxi' 'libxrandr')
# dotnet-sdk:
# clang, zlib: NativeAOT, Mozc
# git, perl, python, bazelisk: Mozc (native/mozc/build-mozc.sh) and dictionaries
# cmake, fcitx5, pkgconf: fcitx5 addon (linux/build.sh)
makedepends=('bazelisk' 'clang' 'cmake' 'dotnet-sdk' 'fcitx5' 'git' 'lld' 'perl' 'pkgconf' 'python')
optdepends=('ibus: use Meltype-Chimera with IBus'
            'fcitx5: use Meltype-Chimera with fcitx5'
            'llama-cpp: Zenzai (context-aware conversion) support')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
# NativeAOT removes symbols during the build process by setting StripSymbols=true.
options=('!strip' '!debug')
install="${pkgname}.install"
source=("${pkgname%-git}::git+https://github.com/akku1139/Meltype-Chimera.git")
sha256sums=('SKIP')

pkgver() {
	cd "$srcdir/${pkgname%-git}"
	printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
	cd "$srcdir/${pkgname%-git}"
	bash native/mozc/build-mozc.sh "$srcdir/mozc"
	bash linux/build.sh
}

package() {
	cd "$srcdir/${pkgname%-git}"
	linux/stage.sh --meltype-dir /opt/meltype-chimera --fcitx5-addondir /usr/lib/fcitx5 linux/build/Meltype-linux "$pkgdir"
}
