# Maintainer: ChenPi11 <wushengwuxi-msctinoulk@outlook.com>
_gitname=msvc-cl
pkgname=msvc-cl-git
pkgver=r6.g3164bbc
pkgrel=1
pkgdesc='MSVC-compatible C/C++ toolchain for MSBuild on Linux'
arch=('any')
url='https://github.com/ChenPi11/msvc-cl'
license=('Unlicense')
depends=('clang' 'binutils')
optdepends=(
    'mono-msbuild: mono msbuild support'
    'dotnet-sdk: dotnet msbuild support'
    'cmd-git: Windows cmd.exe interpreter for build events'
    'g++: C++ standard library and headers for C++ projects'
)
makedepends=('git')
provides=('msvc-cl')
conflicts=('msvc-cl')
options=('!strip')
source=("git+https://github.com/ChenPi11/${_gitname}.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$_gitname"
    printf "r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
    cd "$srcdir/$_gitname"
    make install DESTDIR="$pkgdir" PREFIX=/usr
    install -Dm755 profile.sh "$pkgdir/etc/profile.d/msvc-cl.sh"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
