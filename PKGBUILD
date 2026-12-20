# Maintainer: Andreas Baumann <mail@andreasbaumann.cc>

pkgname=lunduke-term
pkgver=1.1.0
pkgrel=4
# upstream tags a Debian-style packaging revision on top of the 1.1.0 release
_rev=4
# VT engine, statically linked -- pinned by third_party/ghostty-vt.pins
_ghosttyver=1.0.1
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
sha256sums=('cb21ce0a72d7b7a11cb53562107ccf502020ac4f7a3d5e7eb072f2421cb612b1'
            '333dfce97641ef9b536bb9e08907ad86abaaada50e8f7417b70d9284adef37aa'
            '91a4e10960a52bf5bf4b15aa2a2cddaff8a89d6cd903d3055bda4fd17de3356d'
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
