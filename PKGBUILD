# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Stefan Husmann <stefan-husmann@t-online.de>
# Contributor: Andy Weidenbaum <archbaum@gmail.com>

_name=runawk
pkgname="${_name}"
pkgver=1.7.0
pkgrel=1
pkgdesc="AWK wrapper that provides support for modules"
arch=('i686' 'x86_64')
url="https://github.com/cheusov/${_name}"
license=('MIT')
conflicts=("${_name}-git")
depends=('bash')
makedepends=('git' 'bmake' 'mk-configure')

source=("${_name}::git+${url}.git#tag=${_name}-$pkgver")
sha256sums=('SKIP')

_clean_flags() {
  local input=$1 patterns=${2-}
  local -a flags=() kept=() pats=()
  local f pat

  read -ra flags <<< "$input"

  if [[ -n $patterns ]]; then
    IFS='|' read -ra pats <<< "$patterns"
  fi

  for f in "${flags[@]}"; do
    for pat in "${pats[@]}"; do
      # unquoted on purpose: glob match
      # shellcheck disable=SC2254
      case $f in
        $pat) continue 2 ;;
      esac
    done
    kept+=("$f")
  done

  printf '%s\n' "${kept[*]}"
}

prepare() {
  cd "$srcdir/${_name}"

  export PREFIX=/usr SYSCONFDIR=/etc MANDIR=/usr/share/man
  export SUBPRJ_DFLT='runawk modules examples a_getopt doc'
  
  mkc_compiler_settings
}

build() {
  cd "$srcdir/${_name}"

  export PREFIX=/usr SYSCONFDIR=/etc MANDIR=/usr/share/man
  export SUBPRJ_DFLT='runawk modules examples a_getopt doc'

  # https://github.com/cheusov/runawk/issues/8#issuecomment-7126719338
  export MAKEFLAGS=$(_clean_flags "$MAKEFLAGS" '-j*')

  mkcmake all
}

check() {
  cd "$srcdir/${_name}"

  mkcmake test
}

package() {
  cd "$srcdir/${_name}"

  export PREFIX=/usr SYSCONFDIR=/etc MANDIR=/usr/share/man
  export SUBPRJ_DFLT='runawk modules examples a_getopt doc'
  
  mkcmake DESTDIR="$pkgdir" install

  install -Dm644 <(sed -n '2,22p' "${_name}/${_name}.c" | sed 's/^.\*.//; s/^.\*//') "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

