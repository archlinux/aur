# Maintainer: Andreas Baumann <mail@andreasbaumann.cc>

pkgname=lunduke-term
pkgver=1.1.0
pkgrel=5
# upstream tags a Debian-style packaging revision on top of the 1.1.0 release
_rev=5
# VT engine, statically linked -- pinned by third_party/ghostty-vt.pins
_ghosttyver=1.1.0
pkgdesc="Retro CRT-style terminal emulator for the Lunduke Computer Operating System (LCOS)"
arch=('x86_64')
url="https://github.com/BryanLunduke/Lunduke-Term"
license=('GPL-3.0-or-later' 'MIT')
depends=('gtkmm3' 'glib2' 'pango' 'libepoxy' 'libglvnd' 'fontconfig' 'ttf-dejavu')
makedepends=('meson' 'ninja' 'zig')
optdepends=('terminus-font: font used by the CRT-style profiles')
_srcdir="Lunduke-Term-$pkgver-$_rev"
source=("$pkgname-$pkgver-$_rev.tar.gz::$url/archive/refs/tags/v$pkgver-$_rev.tar.gz"
        "https://release.files.ghostty.org/libghostty-vt/$_ghosttyver/libghostty-vt-$_ghosttyver.tar.gz"
        "https://release.files.ghostty.org/libghostty-vt/$_ghosttyver/libghostty-vt-$_ghosttyver-deps.tar.gz"
        "$pkgname-system-zig.patch")
# the helper script wants these as tarballs in third_party/cache, not unpacked
noextract=("libghostty-vt-$_ghosttyver.tar.gz" "libghostty-vt-$_ghosttyver-deps.tar.gz")
sha256sums=('daa3989c66060d653cb317455c72e8ed9be248282ff223c25c08268c92791e0c'
            'e6bc7f1299b57c74c61fbf8d8a05cc102974d0a848731dae568bb7a362eee570'
            'a4165a3ad16193a0740eb77d1b1379d43cfd90f42d42a89bf74ce21794eb5ac8'
            'a5bc91a3215d5bb9293db4acf39cbdcacaf4e472431f0263850bfc32188c0c85')

prepare() {
	cd "$_srcdir"
	patch -Np1 -i "$srcdir/$pkgname-system-zig.patch"
	# pre-fill the tarball cache so the configure-time helper needs no network
	install -Dm644 -t third_party/cache \
		"$srcdir/libghostty-vt-$_ghosttyver.tar.gz" \
		"$srcdir/libghostty-vt-$_ghosttyver-deps.tar.gz"
}

build() {
	export LTERM_ZIG=/usr/bin/zig
	arch-meson "$_srcdir" build
	meson compile -C build
}

package() {
	meson install -C build --destdir "$pkgdir"
	# ship both licenses: ours, and statically-linked libghostty-vt's MIT
	install -Dm644 "$_srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	bsdtar xOf "$srcdir/libghostty-vt-$_ghosttyver.tar.gz" \
		"libghostty-vt-$_ghosttyver/LICENSE" |
		install -Dm644 /dev/stdin \
			"$pkgdir/usr/share/licenses/$pkgname/LICENSE.libghostty-vt"
}
