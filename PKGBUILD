# Maintainer: Jason Graves <j.graves@collaboradev.com>

pkgname=xfce4-finder
pkgver=1.1.0
pkgrel=1
pkgdesc="Smart and intuitive application finder, complete with theme and customization support."
arch=('any')
url="https://github.com/godlikemouse/xfce4-finder/archive/$pkgver.tar.gz"
license=('MIT')
groups=('xfce4')
depends=('glib2' 'gtkmm3' 'garcon' 'xfconf' 'libxfce4util' 'libxfce4ui')
makedepends=('automake' 'autoconf' 'xfce4-dev-tools' 'git')
source=("git+https://github.com/godlikemouse/$pkgname.git")
md5sums=('SKIP')

build() {
	cd "$srcdir/$pkgname"
	./autogen.sh
	./configure
	make
}

package() {
	cd "$srcdir/$pkgname"
	make DESTDIR="$pkgdir/" install

	local paths bindir libexecdir themedir launcher finder_bin
	paths=$(make --no-print-directory -s -f Makefile -f - finder-package-paths <<'EOF'
.PHONY: finder-package-paths
finder-package-paths:
	@printf '%s\n' "$(bindir)" "$(libexecdir)" "$(themedir)"
EOF
	) || return 1
	{
		IFS= read -r bindir
		IFS= read -r libexecdir
		IFS= read -r themedir
	} <<< "$paths" || return 1

	launcher="$pkgdir$bindir/$pkgname"
	finder_bin="$libexecdir/$pkgname/$pkgname"
	install -d "$pkgdir$libexecdir/$pkgname"
	mv "$launcher" "$pkgdir$finder_bin"

	{
		printf '#!/bin/bash\n\n'
		printf 'theme_source=%q\nfinder_bin=%q\n\n' "$themedir" "$finder_bin"
		cat <<'EOF'
if [ -n "${HOME:-}" ]; then
    theme_dir="$HOME/.config/xfce4/finder"
    if mkdir -p -- "$theme_dir"; then
        for theme in "$theme_source"/*.css; do
            [ -f "$theme" ] || continue
            destination="$theme_dir/${theme##*/}"
            if [ ! -e "$destination" ] && [ ! -L "$destination" ]; then
                cp -n -- "$theme" "$destination"
            fi
        done
    fi
fi

exec "$finder_bin" "$@"
EOF
	} > "$launcher"
	chmod 755 "$launcher"
}
