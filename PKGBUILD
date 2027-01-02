# Maintainer: Hyprseat <https://github.com/hyprseat/hyprseat>
#
# Hyprseat from its main branch, with the compositor built from main's patches. Two packages from
# one build: hyprseat-git (the service, the command line, the interface) and
# hyprseat-compositor-git (Hyprland and Aquamarine with Hyprseat's patches, in /opt/hyprseat).

pkgbase=hyprseat-git
pkgname=(hyprseat-git hyprseat-compositor-git)
pkgver=1.0.0beta.1.r18.gda331c3
pkgrel=1
_hyprland=0.57.2
_aquamarine=0.16.0
arch=(x86_64)
url='https://github.com/hyprseat/hyprseat'
license=(BSD-3-Clause)
makedepends=(cargo clang cmake git glaze hyprland-protocols hyprwayland-scanner libbpf meson ninja
             wayland-protocols xorgproto
             # what Hyprland and Aquamarine link to, to build them
             cairo glib2 glslang hyprcursor hyprgraphics hyprlang hyprutils hyprwire lcms2
             libcanberra libdisplay-info libdrm libei libglvnd libinput libx11 libxcb
             libxcomposite libxcursor libxfixes libxkbcommon libxrender lua mesa muparser pango
             pixman re2 sdbus-cpp seatd tomlplusplus util-linux-libs wayland xcb-proto xcb-util
             xcb-util-errors xcb-util-image xcb-util-keysyms xcb-util-renderutil xcb-util-wm)
# no debug package: yay would install it too, eight times this one, and hyprseat's and
# hyprseat-git's own the same files, so that neither could take the other's place
options=(!lto !debug)
source=("hyprseat::git+$url.git"
        "aquamarine-$_aquamarine.tar.gz::https://github.com/hyprwm/aquamarine/archive/v$_aquamarine/aquamarine-$_aquamarine.tar.gz"
        "hyprland-$_hyprland.tar.gz::https://github.com/hyprwm/Hyprland/releases/download/v$_hyprland/source-v$_hyprland.tar.gz")
sha256sums=('SKIP'
            '42339c3096c9de6582c0d71bc86b7e63334a3faf6a2b917d385ad093caf66c3c'
            '34dbec0738ab88c8228caf89385662688ab1601ea58fbe5c60a6b6ab383db46d')

_src=hyprseat

pkgver() {
	cd "$srcdir/$_src"
	git describe --long --tags --abbrev=7 | sed 's/^v//; s/-\(alpha\|beta\|rc\)/\1/; s/\([^-]*-g\)/r\1/; s/-/./g'
}

prepare() {
	cd "$srcdir/aquamarine-$_aquamarine"
	for p in "$srcdir/$_src"/patches/aquamarine/*.patch; do patch -Np1 -i "$p"; done
	cd "$srcdir/hyprland-source"
	for p in "$srcdir/$_src"/patches/hyprland/*.patch; do patch -Np1 -i "$p"; done
	sed -i -e '/find_package.glaze/s/7...<8 //' {.,hyprpm,start}/CMakeLists.txt
	cd "$srcdir/$_src"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
	local stage="$srcdir/stage"
	# the patched Aquamarine, for /opt/hyprseat; Hyprland builds against it and finds it there
	cmake -S "$srcdir/aquamarine-$_aquamarine" -B "$srcdir/aquamarine-build" -G Ninja \
		-DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/opt/hyprseat -DCMAKE_INSTALL_LIBDIR=lib
	cmake --build "$srcdir/aquamarine-build"
	DESTDIR="$stage" cmake --install "$srcdir/aquamarine-build"
	mkdir -p "$srcdir/pkgconfig"
	sed "s|/opt/hyprseat|$stage/opt/hyprseat|g" "$stage/opt/hyprseat/lib/pkgconfig/aquamarine.pc" \
		>"$srcdir/pkgconfig/aquamarine.pc"
	PKG_CONFIG_PATH="$srcdir/pkgconfig" cmake -S "$srcdir/hyprland-source" -B "$srcdir/hyprland-build" -G Ninja \
		-DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/opt/hyprseat -DCMAKE_INSTALL_LIBDIR=lib \
		-DCMAKE_INSTALL_RPATH=/opt/hyprseat/lib -DBUILD_TESTING=OFF
	cmake --build "$srcdir/hyprland-build"

	cd "$srcdir/$_src"
	export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
	cargo build --frozen --release -p hyprseatd -p hyprseat-overlay -p hyprseat-app
	make -C agent
}

check() {
	cd "$srcdir/$_src"
	export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
	cargo test --frozen --release -p hyprseatd -p hyprseat-overlay -p hyprseat-app
}

package_hyprseat-git() {
	pkgdesc='Seats on one computer: lend a monitor and a keyboard from your Hyprland desktop to another user (main branch)'
	provides=("hyprseat=${pkgver%%.r*}")
	conflicts=(hyprseat)
	# not "=": yay installs the compositor first, by itself, and pacman would refuse it
	depends=("hyprseat-compositor-git>=$pkgver" cairo glib2 glibc hicolor-icon-theme libbpf libbpf.so libgcc libnotify pam pango pipewire pipewire-pulse polkit quickshell
	         sddm systemd ttf-material-symbols-variable wayland wireplumber)
	optdepends=('hyprlock: hyprseat lock at a seat'
	            'cryptsetup: unlock encrypted sticks'
	            'exfatprogs: format a stick as exFAT'
	            'dosfstools: format a stick as FAT32')
	backup=(etc/hyprseat/policy.conf etc/pam.d/hyprseat etc/pam.d/hyprseat-login)
	install=hyprseat.install
	cd "$srcdir/$_src"
	scripts/package-files.sh "$pkgdir" target/release
	mv "$pkgdir/usr/share/licenses/hyprseat" "$pkgdir/usr/share/licenses/$pkgname"
}

package_hyprseat-compositor-git() {
	pkgdesc="Hyprland $_hyprland and Aquamarine $_aquamarine with Hyprseat's patches from its main branch, in /opt/hyprseat"
	provides=("hyprseat-compositor=${pkgver%%.r*}")
	conflicts=(hyprseat-compositor)
	depends=(cairo glib2 glslang hyprcursor hyprgraphics hyprlang hyprutils hyprwire lcms2
	         libcanberra libdisplay-info libdrm libei libglvnd libinput libx11 libxcb libxcomposite
	         libxcursor libxfixes libxkbcommon libxrender lua mesa muparser opengl-driver pango
	         pixman re2 sdbus-cpp seatd systemd-libs tomlplusplus util-linux-libs wayland
	         xcb-util xcb-util-errors xcb-util-image xcb-util-keysyms xcb-util-renderutil
	         xcb-util-wm xorg-xwayland
	         # the "Hyprland (Hyprseat)" session starts through it
	         uwsm)
	# and the libraries by soname, which makepkg versions as built (libdisplay-info.so=3-64): pacman
	# then refuses an upgrade that would take one from under this build, instead of leaving a
	# compositor, and with it the login screen, that cannot start. A rebuild comes after the
	# upgrade, not before: the site's Troubleshooting has the two commands.
	depends+=(libcanberra.so libdisplay-info.so libeis.so libhyprcursor.so libhyprgraphics.so
	          libhyprutils.so libhyprwire.so libinput.so liblcms2.so libre2.so libreadline.so
	          libseat.so)
	cp -a "$srcdir/stage/." "$pkgdir/"
	DESTDIR="$pkgdir" cmake --install "$srcdir/hyprland-build"
	# hyprpm and the plugin headers belong to the system's Hyprland
	find "$pkgdir" -name '*hyprpm*' -delete
	rm -rf "$pkgdir/opt/hyprseat/include" "$pkgdir/opt/hyprseat/lib/pkgconfig" "$pkgdir/opt/hyprseat/share/pkgconfig"
	find "$pkgdir" -type d -empty -delete
	# what `hyprseat doctor` says it runs: name, release, patches, the patches' source
	local n_aq n_hl
	n_aq=$(ls "$srcdir/$_src"/patches/aquamarine/*.patch | wc -l)
	n_hl=$(ls "$srcdir/$_src"/patches/hyprland/*.patch | wc -l)
	local rev
	rev=$(git -C "$srcdir/$_src" rev-parse --short HEAD)
	printf 'aquamarine %s %s hyprseat-%s\nHyprland %s %s hyprseat-%s\n' \
		"$_aquamarine" "$n_aq" "$rev" "$_hyprland" "$n_hl" "$rev" |
		install -Dm644 /dev/stdin "$pkgdir/opt/hyprseat/share/hyprseat/versions"
	install -Dm644 "$srcdir/$_src/packaging/arch/hyprland-hyprseat.desktop" \
		"$pkgdir/usr/share/wayland-sessions/hyprland-hyprseat.desktop"
	# the session's start: the system's Hyprland when this one cannot start
	install -Dm755 "$srcdir/$_src/packaging/arch/hyprseat-start-hyprland" \
		"$pkgdir/opt/hyprseat/bin/hyprseat-start-hyprland"
	install -Dm644 "$srcdir/hyprland-source/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.Hyprland"
	install -Dm644 "$srcdir/aquamarine-$_aquamarine/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.aquamarine"
}
