# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=gputaskman
pkgname=$_pkgname-bin
pkgver=0.5.0
pkgrel=1
pkgdesc='An htop for what is inside your GPU: per-process VRAM, engines and LLM buffer breakdown'
arch=('x86_64' 'aarch64')
url='https://github.com/shanselman/gputaskman'
license=('MIT')
depends=('zlib')
optdepends=('nvidia-utils: NVIDIA telemetry via NVML (AMD/Intel GPUs use DRM fdinfo, no extra deps)')
provides=("gputaskman=$pkgver")
conflicts=('gputaskman')
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/${_pkgname}-$pkgver-linux-x64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/${_pkgname}-$pkgver-linux-arm64.tar.gz")
sha256sums_x86_64=('f5a5d9bffb48cbef1145808c13906684acf028d5d80abde3cb9690316378021c')
sha256sums_aarch64=('024af60164ac4e3950bb053a1d545592bf75981c7eefacfe8d290365bfb3dfa0')
options=('!debug')

package() {
	cd "$_pkgname-$pkgver-linux-"*

	# PyInstaller onedir tree: launcher resolves _internal beside itself
	install -d "$pkgdir/usr/lib/$pkgname"
	cp -a gputaskman _internal "$pkgdir/usr/lib/$pkgname/"

	# upstream ships two console entry points: gputaskman and gtm; the
	# PyInstaller bootloader locates _internal via /proc/self/exe, so
	# symlinks into the lib tree work without a shell wrapper
	install -d "$pkgdir/usr/bin"
	ln -s /usr/lib/$pkgname/gputaskman "$pkgdir/usr/bin/gputaskman"
	ln -s /usr/lib/$pkgname/gputaskman "$pkgdir/usr/bin/gtm"

	install -d "$pkgdir/usr/share/licenses/$pkgname"
	install -m644 LICENSE PYTHON-LICENSE.txt THIRD-PARTY-NOTICES.txt \
		"$pkgdir/usr/share/licenses/$pkgname/"
	cp -a licenses "$pkgdir/usr/share/licenses/$pkgname/licenses"
	install -Dm644 README.txt "$pkgdir/usr/share/doc/$pkgname/README.txt"
}
