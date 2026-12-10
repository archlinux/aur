# Maintainer: zoorat <zoorat [at] protonmail [dot] com>
# Contributor: PolpOnline <aur at t0mmy dot anonaddy dot com>
# Contributor: Jack Chen <redchenjs@live.com>

pkgname=motrix-bin
pkgver=2.5.2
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
sha256sums_x86_64=('18120fe740c1ff1442b18a3e453ac776e2adf13d6562426978b4a10cd32ecc3f')
sha256sums_aarch64=('53e15496ddd4f8a6d635c22168764e4582f12da5be91633024553d053450715f')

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
