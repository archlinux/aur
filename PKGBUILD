pkgname=nfs2se-git
pkgver=2.0.0.r273.g83dea63
pkgrel=1
pkgdesc='Cross-platform wrapper for the Need For Speed™ II SE game with 3D acceleration and TCP protocol!'
arch=('x86_64')
url='https://github.com/zaps166/NFSIISE'
license=('MIT')
depends=('sdl3' 'libgl')
makedepends=('cmake' 'ninja' 'python' 'git')
source=('git+https://github.com/zaps166/NFSIISE'
        'nfs2se')
sha256sums=('SKIP'
            '587394a5bc22bce1ab2e15b4a5080f5246964a8586ca78c825fc6fdfb2841e68')
install=nfs2se-git.install
options=(!lto)

pkgver()
{
	cd "$srcdir/NFSIISE"
	local version
	version=$(sed -n 's/^project(nfs2se VERSION \([0-9.]*\).*/\1/p' src/CMakeLists.txt)
	printf '%s.r%s.g%s\n' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare()
{
	cd "$srcdir/NFSIISE"
	git submodule update --init src/asm src/third_party/toml++
}

build()
{
	cd "$srcdir/NFSIISE"
	cmake -S src -B build -G Ninja -DCMAKE_BUILD_TYPE=Release
	cmake --build build
}

package()
{
	cd "$srcdir/NFSIISE"

	install -Dm755 build/nfs2se "$pkgdir/opt/nfs2se/nfs2se"
	install -Dm755 "$srcdir/nfs2se" "$pkgdir/usr/bin/nfs2se"

	install -Dm644 "Need For Speed II SE/nfs2se.desktop" "$pkgdir/usr/share/applications/nfs2se.desktop"
	install -Dm644 "Need For Speed II SE/nfs2se.png" "$pkgdir/usr/share/icons/hicolor/32x32/apps/nfs2se.png"

	install -d "$pkgdir/opt/nfs2se"
	install -m644 "Need For Speed II SE"/text.* "$pkgdir/opt/nfs2se"
}
