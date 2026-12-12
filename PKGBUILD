# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Junker

_name=haxor-font
pkgname="${_name}-git"
pkgver=r99.31e53c0
pkgrel=1
pkgdesc='Haxor Terminal bitmap fonts'
arch=('any')
url='https://github.com/metan-ucw/fonts'
license=('GPL-2.0-or-later')
provides=("${_name}")
conflicts=("${_name}")
makedepends=('git' 'xorg-bdftopcf' 'coreutils' 'awk' 'grep')

source=("$pkgname::git+$url")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$pkgname"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

_fix_bdf_chars() {
    local file="$1"
    [[ -f "$file" ]] || { echo "No such file: $file" >&2; return 1; }

    # 1) Read the declared CHARS value (strip \r in case of CRLF files)
    local declared=$(awk '/^CHARS[[:space:]]/ {print $2; exit}' "$file" | tr -d '\r')
    if [[ -z "$declared" ]]; then
        echo "[ERR] No CHARS line in $file" >&2
        return 1
    fi

    # 2) Count actual STARTCHAR entries
    local actual=$(grep -c '^STARTCHAR' "$file" || true)
    actual=${actual:-0}

    # 3) Compare and fix if needed
    if [[ "$declared" -eq "$actual" ]]; then
        echo "[OK!] $file already correct (CHARS $actual)"
        return 0
    fi

    local tmp=$(mktemp) || return 1
    awk -v n="$actual" '
        !done && /^CHARS[[:space:]]/ { print "CHARS " n; done=1; next }
        { print }
    ' "$file" > "$tmp" || { rm -f "$tmp"; return 1; }

    # overwrite in place, preserving perms/inode
    cat "$tmp" > "$file"

    rm -f "$tmp"
    echo "[FIX] Fixed $file: CHARS $declared --> $actual"
}

prepare() {
    cd "$srcdir/$pkgname"

    for f in *.bdf; do
        _fix_bdf_chars "$f"
    done
}

build() {
    cd "$srcdir/$pkgname"
    make
}

package() {
    cd "$srcdir/$pkgname"
    make DESTDIR="$pkgdir/" install

    install -Dm644 *.bdf "$pkgdir/usr/share/fonts/haxor/"
}

