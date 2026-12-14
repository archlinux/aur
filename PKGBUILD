# Maintainer: jacopotediosi <jacopotediosi at gmail dot com>

pkgname=opengrep-git
pkgver=2.1.0.r63.g99525bf
pkgrel=1

pkgdesc="Lightweight static analysis for many languages. Fork of semgrep (git version)"
arch=('x86_64' 'aarch64')
url="https://github.com/opengrep/opengrep"
license=('LGPL-2.1-only')

depends=(
  'ca-certificates'
  'gcc-libs'
  'git'
  'glibc'
  'gmp'
  'libev'
  'pcre2>=10.43'
  'tree-sitter'
  'zstd'
)
makedepends=(
  'dune'
  'git'
  'ocaml>=5.3.0'
  'ocamlbuild'
  'opam'
  'pkgconf'
  'rsync'
)

conflicts=('opengrep')
provides=("opengrep=${pkgver}")

source=(
  "${pkgname}::git+https://github.com/opengrep/opengrep.git"

  # opam pin-depends (see opam/semgrep.opam)
  "memprof-limits::git+https://gitlab.com/dimitris-m/memprof-limits.git#branch=dm/ocaml-5.3.0-opengrep"
  "memtrace::git+https://github.com/opengrep/memtrace.git#branch=dm/multicore-memprof-limits-compat"
  "visitors::git+https://github.com/opengrep/visitors.git#branch=full-arity"

  # Git submodules (see .gitmodules)
  "git+https://github.com/opengrep/ocaml-tree-sitter-core.git"
  "git+https://github.com/opengrep/opengrep-crystal"
  "git+https://github.com/opengrep/semgrep-apex.git"
  "git+https://github.com/opengrep/semgrep-bash"
  "git+https://github.com/opengrep/semgrep-c-sharp"
  "git+https://github.com/opengrep/semgrep-cairo"
  "git+https://github.com/opengrep/semgrep-circom.git"
  "git+https://github.com/opengrep/semgrep-clojure.git"
  "git+https://github.com/opengrep/semgrep-cpp"
  "git+https://github.com/opengrep/semgrep-dart.git"
  "git+https://github.com/opengrep/semgrep-dockerfile"
  "git+https://github.com/opengrep/semgrep-elixir.git"
  "git+https://github.com/opengrep/semgrep-go"
  "git+https://github.com/opengrep/semgrep-hack.git"
  "git+https://github.com/opengrep/semgrep-hcl"
  "git+https://github.com/opengrep/semgrep-html.git"
  "git+https://github.com/opengrep/semgrep-java"
  "git+https://github.com/opengrep/semgrep-jsonnet.git"
  "git+https://github.com/opengrep/semgrep-julia.git"
  "git+https://github.com/opengrep/semgrep-kotlin.git"
  "git+https://github.com/opengrep/semgrep-lua"
  "git+https://github.com/opengrep/semgrep-move-on-aptos.git"
  "git+https://github.com/opengrep/semgrep-move-on-sui.git"
  "git+https://github.com/opengrep/semgrep-ocaml.git"
  "git+https://github.com/opengrep/semgrep-php"
  "git+https://github.com/opengrep/semgrep-promql.git"
  "git+https://github.com/opengrep/semgrep-proto.git"
  "git+https://github.com/opengrep/semgrep-python.git"
  "git+https://github.com/opengrep/semgrep-ql"
  "git+https://github.com/opengrep/semgrep-r"
  "git+https://github.com/opengrep/semgrep-ruby.git"
  "git+https://github.com/opengrep/semgrep-rust"
  "git+https://github.com/opengrep/semgrep-solidity.git"
  "git+https://github.com/opengrep/semgrep-swift.git"
  "git+https://github.com/opengrep/semgrep-tsx"
  "git+https://github.com/opengrep/semgrep-typescript"
  "git+https://github.com/semgrep/pcre2-ocaml"
  "git+https://github.com/semgrep/semgrep-rules.git"
  "git+https://github.com/semgrep/testo.git"
)

b2sums=("${source[@]/*/SKIP}")

pkgver() {
  cd ${pkgname}

  # Release tags only
  git describe --long --tags --abbrev=7 --match='v[0-9]*' --exclude='*-*' |
    sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd ${pkgname}

  # Point each submodule to the source array clone named after its URL
  local _key _url
  git submodule init
  while read -r _key _url; do
    _url="${_url##*/}"
    git config "${_key}" "${srcdir}/${_url%.git}"
  done < <(git config -f .gitmodules --get-regexp '\.url$')
  git -c protocol.file.allow=always submodule update
}

_env() {
  export OPAMROOT="${srcdir}/opam-root"
  export OPAMSWITCH="${pkgname}"
  export OPAMYES=1
  export OPAMERRLOGLEN=0
  export OCAMLPATH="${OPAMROOT}/${OPAMSWITCH}/lib"

  export TREESITTER_INCDIR=/usr/include
  export TREESITTER_LIBDIR=/usr/lib
}

build() {
  cd ${pkgname}

  _env

  # Reuse the opam switch of a previous build, unless it is missing or the system OCaml changed
  if [[ "$(opam exec -- ocamlc -version 2>/dev/null)" == "$(ocamlc -version)" ]]; then
    opam update
  else
    rm -rf "${OPAMROOT}"
    opam init --bare --disable-sandboxing --no-setup
    opam switch create "${OPAMSWITCH}" ocaml-system
    # Use the system dune and ocamlbuild instead of building them with opam
    opam install --fake dune ocamlbuild
  fi

  opam pin add -n -k path memprof-limits.dev "${srcdir}/memprof-limits"
  opam pin add -n -k path memtrace.dev       "${srcdir}/memtrace"
  opam pin add -n -k path visitors.dev       "${srcdir}/visitors"

  LDFLAGS= OPAMSOLVERTIMEOUT=1200 opam install \
    --assume-depexts \
    --ignore-pin-depends \
    --deps-only \
    ./opam/semgrep.opam \
    ./libs/ocaml-tree-sitter-core/tree-sitter.opam

  opam exec -- dune build _build/install/default/bin/opengrep
}

check() {
  cd ${pkgname}

  _env

  # LANG=C is needed for the e2e and git tests to pass. GIT_DISCOVERY_ACROSS_FILESYSTEM keeps
  # Git's non-repository diagnostic stable across filesystem boundaries.
  LANG=C GIT_DISCOVERY_ACROSS_FILESYSTEM=1 opam exec -- make core-test
}

package() {
  cd ${pkgname}

  install -Dm 755 bin/opengrep -t "${pkgdir}/usr/bin/"
  install -Dm 644 README.md -t    "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm 644 LICENSE -t      "${pkgdir}/usr/share/licenses/${pkgname}"
}
