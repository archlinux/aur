# Maintainer: zoorat <zoorat [at] protonmail [dot] com>
# Contributor: PolpOnline <aur at t0mmy dot anonaddy dot com>
# Contributor: Jack Chen <redchenjs@live.com>

pkgname=motrix-bin
pkgver=2.7.2
pkgrel=1

pkgdesc="A full-featured download manager (binary version)"
arch=('x86_64' 'aarch64')
url="https://github.com/agalwood/Motrix"
options=('!strip' '!debug') # The upstream has already done strip.
license=('MIT')

conflicts=('motrix' 'motrix-git' 'motrix-beta-bin')
provides=('motrix')
depends=(
	alsa-lib at-spi2-core cairo expat gcc-libs glib2 glibc gtk3 libcups libdrm
	libnotify libsecret libx11 libxcb libxcomposite libxdamage libxext libxfixes
	libxkbcommon libxrandr mesa nspr nss pango xdg-utils
)
optdepends=('libayatana-appindicator: system tray integration')
changelog="changelog.md"

source=("LICENSE::https://raw.githubusercontent.com/agalwood/Motrix/v${pkgver}/LICENSE")
sha256sums=('f3bf2a4fd9eef124016cd77d742cddb36642c76ebc245ab97493e4e299ae06e3')
sha256sums_x86_64=('05e8afaf3011b2b3a2737dd0e6b49d9945d8cda49e419e837a66968a1dc78d09')
sha256sums_aarch64=('a10e6a646b862fdd4261f954c7b47d0441bb2f13f063653b1943706f6b9acc02')

source_x86_64=("https://github.com/agalwood/Motrix/releases/download/v${pkgver}/Motrix-${pkgver}-x64.pacman")
source_aarch64=("https://github.com/agalwood/Motrix/releases/download/v${pkgver}/Motrix-${pkgver}-aarch64.pacman")

package() {
	local _arch=x64
	[[ $CARCH == aarch64 ]] && _arch=aarch64

	# Upstream artifacts are zstd-compressed archives without the outer tarball.
	tar --zstd -xf "$srcdir/Motrix-${pkgver}-${_arch}.pacman" -C "$pkgdir/"
	rm -f "$pkgdir/.INSTALL" "$pkgdir/.PKGINFO"

	# The file list is rebuilt by makepkg, so drop the upstream MTREE that would
	# otherwise omit the link and directories added below.
	rm -f "$pkgdir/.MTREE"

	mkdir -p "$pkgdir/usr/bin"
	ln -s '/opt/Motrix/motrix' "$pkgdir/usr/bin/motrix"

	install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

	# Upstream .INSTALL marks chrome-sandbox SUID only when user namespaces are
	# unavailable; without that hook the binary must stay non-SUID.
	chmod 0755 "$pkgdir/opt/Motrix/chrome-sandbox"
}
