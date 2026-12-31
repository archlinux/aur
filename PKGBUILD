# Maintainer: Julian Houba <info@craftingdragon.ch>
pkgname=opengrep
pkgver=2.3.0
pkgrel=1
_opengrep_commit=e18bd8098bd95d27f9718058b62a4a7d0403a9d7 #tag=v2.3.0
_memprof_limits_commit=c2cced325a93d2271379f0712db85867b29dbee1
_visitors_commit=e18a7a67150a54a3aef51661e0317cacc313d764
_semgrep_apex_commit=f2a235f997379033a8c64f0962d5ef1252629a0a
_semgrep_cairo_commit=3e4d0ded8fc62dbb03232193721bf6bb376bfc62
_semgrep_circom_commit=66a0ff265c38a31240162d0011190b5bdd85efd5
_semgrep_cpp_commit=8625a5341aebb93c62eb953f6a66fc1083dffe84
_opengrep_crystal_commit=f279484792c259278c4e135e8f1048bbcea7c358
_semgrep_c_sharp_commit=32e780f56df16c12bf726996564c9d80bf54d02c
_semgrep_dart_commit=cb3c48321fdab5485d2c1f92c99c78425543e59d
_semgrep_elixir_commit=681f90052720f4bc1c2fd2c2547771f6029917f0
_semgrep_go_commit=b36632089866c9223ce5bd31a0353627a48f50f9
_semgrep_hack_commit=f1adb0ae2b0e77a5181de5a98f55055435b0aa57
_semgrep_html_commit=827d34d593016cd34324f3a3b46248022cf613b6
_semgrep_java_commit=7b6cb9d41b74a6f21133cc9a9cc0a2e60ff2af6f
_semgrep_jsonnet_commit=a9e8d4c35acfa457e6649f4f54c467f5575e6777
_semgrep_julia_commit=31bcd2dcaa9beb1580f60c81a133037f7fad0a40
_semgrep_kotlin_commit=97203482e0aa1a88f25bfe4880fc05230524eb5a
_semgrep_clojure_commit=0c4985d4f26c019ca15ff5ea7b8b525f4128e0df
_semgrep_lua_commit=073f283a0fa4144f941199e869fd787d8e3ce338
_semgrep_move_on_aptos_commit=74276d40735ccb584d341144308f84c31b0384f9
_semgrep_move_on_sui_commit=f1fc8f468c21e26d0c3dfafdea7e9888bdfb97e8
_semgrep_ocaml_commit=ee015c07fc8b99250875d796da5aec0888eaa8fe
_semgrep_php_commit=0b9dd47725c12481017485d9882e375fda26e142
_semgrep_promql_commit=a6ac8bf5a35e2078b50098cbb5f64bf259c31875
_semgrep_proto_commit=25bae8f9d0b9f56f4914fd3d2adcee754fd241d8
_semgrep_python_commit=444327263390b07b66bb13c0a91848c7767d9af2
_semgrep_ql_commit=853a990a50b71f0ca24e3732dccff5c8c54e874d
_semgrep_r_commit=2c556b67422a627e0325589f71fc1394b5750c98
_semgrep_ruby_commit=bf09252137a27dc29a8d9da82d4d5a4527bda46b
_semgrep_rust_commit=49f0465e8b582074abe8b00962a143a93037d56e
_semgrep_solidity_commit=e101c0c6c8c86bd5ff02f1d3a737cb3e3bebe498
_semgrep_swift_commit=61d1550d1b4aee70f7e00457d3121e4f1d3c0d47
_semgrep_hcl_commit=e42e9d924de848c784e4ab46c571bff5145d245e
_semgrep_tsx_commit=7ac5f5c3cff068fb937b5947119e4fec63d09108
_semgrep_typescript_commit=85ee7fdc93e01ea1f3f5f83864b0fde5ff8c18e0
_ocaml_tree_sitter_core_commit=1392efc21e60d5acde72d0d1c6586f5692fedace
_pcre2_ocaml_commit=4e0a44486bb518b7a24ca11286c4b03a8d51e17e
_testo_commit=99a0d4f08d9cbabc87d10da94a534ce8a1220cd9
_semgrep_rules_commit=f0a382de1184139c5a356eb64ccd9bdfcc8ce526
_memtrace_commit=874e70b283cf8bd7734d5c598dc176d0eb2547f3
_opam_switch_stamp=6
pkgdesc="Lightweight static analysis for many languages. Fork of semgrep"
arch=('x86_64' 'aarch64')
url="https://github.com/opengrep/opengrep"
license=('LGPL-2.1-only')

depends=(
  'glibc'
  'libgcc'
  'libstdc++'
  'zstd'
  'git'
  'ca-certificates'
  'gmp'
  'libev'
  'pcre2>=10.43'
  'tree-sitter'
)
makedepends=(
  'dune'
  'ocaml>=5.3.0'
  'ocamlbuild'
  'opam'
  'pkgconf'
  'rsync'
)

_submodules=(
  "languages/apex/tree-sitter/semgrep-apex|languages/apex/tree-sitter/semgrep-apex|semgrep-apex|https://github.com/opengrep/semgrep-apex.git|${_semgrep_apex_commit}"
  "OSS/languages/cairo/tree-sitter/semgrep-cairo|languages/cairo/tree-sitter/semgrep-cairo|semgrep-cairo|https://github.com/opengrep/semgrep-cairo|${_semgrep_cairo_commit}"
  "OSS/languages/circom/tree-sitter/semgrep-circom|languages/circom/tree-sitter/semgrep-circom|semgrep-circom|https://github.com/opengrep/semgrep-circom.git|${_semgrep_circom_commit}"
  "OSS/languages/cpp/tree-sitter/semgrep-cpp|languages/cpp/tree-sitter/semgrep-cpp|semgrep-cpp|https://github.com/opengrep/semgrep-cpp|${_semgrep_cpp_commit}"
  "OSS/languages/crystal/tree-sitter/opengrep-crystal|languages/crystal/tree-sitter/opengrep-crystal|opengrep-crystal|https://github.com/opengrep/opengrep-crystal|${_opengrep_crystal_commit}"
  "OSS/languages/csharp/tree-sitter/semgrep-c-sharp|languages/csharp/tree-sitter/semgrep-c-sharp|semgrep-c-sharp|https://github.com/opengrep/semgrep-c-sharp|${_semgrep_c_sharp_commit}"
  "OSS/languages/dart/tree-sitter/semgrep-dart|languages/dart/tree-sitter/semgrep-dart|semgrep-dart|https://github.com/opengrep/semgrep-dart.git|${_semgrep_dart_commit}"
  "OSS/languages/elixir/tree-sitter/semgrep-elixir|languages/elixir/tree-sitter/semgrep-elixir|semgrep-elixir|https://github.com/opengrep/semgrep-elixir.git|${_semgrep_elixir_commit}"
  "OSS/languages/go/tree-sitter/semgrep-go|languages/go/tree-sitter/semgrep-go|semgrep-go|https://github.com/opengrep/semgrep-go|${_semgrep_go_commit}"
  "OSS/languages/tree-sitter-lang/semgrep-hack|languages/hack/tree-sitter/semgrep-hack|semgrep-hack|https://github.com/opengrep/semgrep-hack.git|${_semgrep_hack_commit}"
  "OSS/languages/html/tree-sitter/semgrep-html|languages/html/tree-sitter/semgrep-html|semgrep-html|https://github.com/opengrep/semgrep-html.git|${_semgrep_html_commit}"
  "OSS/languages/java/tree-sitter/semgrep-java|languages/java/tree-sitter/semgrep-java|semgrep-java|https://github.com/opengrep/semgrep-java|${_semgrep_java_commit}"
  "OSS/languages/jsonnet/tree-sitter/semgrep-jsonnet|languages/jsonnet/tree-sitter/semgrep-jsonnet|semgrep-jsonnet|https://github.com/opengrep/semgrep-jsonnet.git|${_semgrep_jsonnet_commit}"
  "OSS/languages/julia/tree-sitter/semgrep-julia|languages/julia/tree-sitter/semgrep-julia|semgrep-julia|https://github.com/opengrep/semgrep-julia.git|${_semgrep_julia_commit}"
  "OSS/languages/kotlin/tree-sitter/semgrep-kotlin|languages/kotlin/tree-sitter/semgrep-kotlin|semgrep-kotlin|https://github.com/opengrep/semgrep-kotlin.git|${_semgrep_kotlin_commit}"
  "OSS/languages/lisp/tree-sitter/semgrep-clojure|languages/lisp/tree-sitter/semgrep-clojure|semgrep-clojure|https://github.com/opengrep/semgrep-clojure.git|${_semgrep_clojure_commit}"
  "OSS/languages/lua/tree-sitter/semgrep-lua|languages/lua/tree-sitter/semgrep-lua|semgrep-lua|https://github.com/opengrep/semgrep-lua|${_semgrep_lua_commit}"
  "OSS/languages/move-on-aptos/tree-sitter/semgrep-move-on-aptos|languages/move_on_aptos/tree-sitter/semgrep-move-on-aptos|semgrep-move-on-aptos|https://github.com/opengrep/semgrep-move-on-aptos.git|${_semgrep_move_on_aptos_commit}"
  "OSS/languages/move_on_sui/tree-sitter/semgrep-move-on-sui|languages/move_on_sui/tree-sitter/semgrep-move-on-sui|semgrep-move-on-sui|https://github.com/opengrep/semgrep-move-on-sui.git|${_semgrep_move_on_sui_commit}"
  "OSS/languages/ocaml/tree-sitter/semgrep-ocaml|languages/ocaml/tree-sitter/semgrep-ocaml|semgrep-ocaml|https://github.com/opengrep/semgrep-ocaml.git|${_semgrep_ocaml_commit}"
  "OSS/languages/php/tree-sitter/semgrep-php|languages/php/tree-sitter/semgrep-php|semgrep-php|https://github.com/opengrep/semgrep-php|${_semgrep_php_commit}"
  "OSS/languages/promql/tree-sitter/semgrep-promql|languages/promql/tree-sitter/semgrep-promql|semgrep-promql|https://github.com/opengrep/semgrep-promql.git|${_semgrep_promql_commit}"
  "OSS/languages/protobuf/tree-sitter/semgrep-proto|languages/protobuf/tree-sitter/semgrep-proto|semgrep-proto|https://github.com/opengrep/semgrep-proto.git|${_semgrep_proto_commit}"
  "OSS/languages/python/tree-sitter/semgrep-python|languages/python/tree-sitter/semgrep-python|semgrep-python|https://github.com/opengrep/semgrep-python.git|${_semgrep_python_commit}"
  "OSS/languages/ql/tree-sitter/semgrep-ql|languages/ql/tree-sitter/semgrep-ql|semgrep-ql|https://github.com/opengrep/semgrep-ql|${_semgrep_ql_commit}"
  "OSS/languages/r/tree-sitter/semgrep-r|languages/r/tree-sitter/semgrep-r|semgrep-r|https://github.com/opengrep/semgrep-r|${_semgrep_r_commit}"
  "OSS/languages/ruby/tree-sitter/semgrep-ruby|languages/ruby/tree-sitter/semgrep-ruby|semgrep-ruby|https://github.com/opengrep/semgrep-ruby.git|${_semgrep_ruby_commit}"
  "OSS/languages/rust/tree-sitter/semgrep-rust|languages/rust/tree-sitter/semgrep-rust|semgrep-rust|https://github.com/opengrep/semgrep-rust|${_semgrep_rust_commit}"
  "OSS/languages/solidity/tree-sitter/semgrep-solidity|languages/solidity/tree-sitter/semgrep-solidity|semgrep-solidity|https://github.com/opengrep/semgrep-solidity.git|${_semgrep_solidity_commit}"
  "OSS/languages/swift/tree-sitter/semgrep-swift|languages/swift/tree-sitter/semgrep-swift|semgrep-swift|https://github.com/opengrep/semgrep-swift.git|${_semgrep_swift_commit}"
  "OSS/languages/terraform/tree-sitter/semgrep-hcl|languages/terraform/tree-sitter/semgrep-hcl|semgrep-hcl|https://github.com/opengrep/semgrep-hcl|${_semgrep_hcl_commit}"
  "OSS/languages/typescript/tree-sitter/semgrep-tsx|languages/typescript/tree-sitter/semgrep-tsx|semgrep-tsx|https://github.com/opengrep/semgrep-tsx|${_semgrep_tsx_commit}"
  "OSS/languages/typescript/tree-sitter/semgrep-typescript|languages/typescript/tree-sitter/semgrep-typescript|semgrep-typescript|https://github.com/opengrep/semgrep-typescript|${_semgrep_typescript_commit}"
  "OSS/libs/ocaml-tree-sitter-core|libs/ocaml-tree-sitter-core|ocaml-tree-sitter-core|https://github.com/opengrep/ocaml-tree-sitter-core.git|${_ocaml_tree_sitter_core_commit}"
  "OSS/libs/pcre2|libs/pcre2|pcre2-ocaml|https://github.com/semgrep/pcre2-ocaml|${_pcre2_ocaml_commit}"
  "OSS/libs/testo|libs/testo|testo|https://github.com/semgrep/testo.git|${_testo_commit}"
  "OSS/tests/semgrep-rules|tests/semgrep-rules|semgrep-rules|https://github.com/semgrep/semgrep-rules.git|${_semgrep_rules_commit}"
)

source=(
  "${pkgname}::git+https://github.com/opengrep/opengrep.git#commit=${_opengrep_commit}"
  "memprof-limits::git+https://gitlab.com/dimitris-m/memprof-limits.git#commit=${_memprof_limits_commit}"
  "memtrace::git+https://github.com/opengrep/memtrace.git#commit=${_memtrace_commit}"
  "visitors::git+https://github.com/opengrep/visitors.git#commit=${_visitors_commit}"
)

sha256sums=('5a2b7a482f11d2cfd580144af9c35a581f21b722fedb0481fd495a9c7e35ee61'
            'f00565119cc3e4adbdfc19fb8bf4e42678ffd657d67243c659965c72e27ac640'
            '3258cf36ff1f4b07f54cfb161aa2f53b458ad913345685702708d9e4d5af9785'
            '7b64c6b353071cf2068828d67daa7555ac1ed3c07aa16ef627982335feadbf6e'
            'a572e9cc69d35af6fdb257ec8f12272ddff43d6406bb70d9451df5bd9afb1e26'
            '4e068498ba053adc74414f5cbe491291f371883f040fe9fedd79d3f286abac32'
            'd7f7c941f15b1b79b71d038a3958ab9efbe3200306fe0c639901bbd225d50c42'
            'dbc997010e02f67524dd8a373cdccaff40041ebc3d50cc67cc98623619eac5b2'
            'ecf23231b9b1c66ecd0f13ed0d91b6c9bc95e4d0dbcced6f2d85a7f5d86af8e6'
            '1c1ed26d1c21156545df02258fb01eab06f74f9252a1a673dfd1d510887f7c7f'
            '64059df577ba7925750f29eb6cce3eaba741fcca4c7b04469882ee7b7f46c464'
            'e2fb3bc8b1d75779d63b9b47c67d4b360af07dbd8294e5587928628ffb198ecd'
            'bbc14d180c44087c7096f7c39267c304a6dd5251e59c2b8726c42f0b02dba4a7'
            'a3838336f631033a61388581fe96a2b1ee21ac665a07636b279f2e222e095f1e'
            '748584bf1747ef8ba1908cd6974eeb434d554b978f62d9c6e7fa407b43c1167a'
            'cc32df1dbe53b86cd1202f92fe5ed7821c6cc81ef2483ff59a8cc7f42edb751e'
            'b4235aece45e14f308df7a0ad904db79c5d4ea388c6a11f7584a463cef8068e2'
            '28ef4a226cccdc5a4ce72a058c982002c572c8f4ad27a66373960d4b128b9549'
            'a6a14e0a0ba45f7f3b14b8328be8435dab4f10f89fef7cd83bb4ebbe7de545a4'
            '97aed2708a15aa1b672d869cb80f0d127f26b257639031c75219be792e0cd392'
            '1c3783305938531115498bb564b0c0b41e92ff635bc6b5d5872732b3976cd784'
            'd9eb6f11a8f1f412cae299d2eb2bfa6b7cf945eb02f4ed5faa3698af607dc0ba'
            '9142f826b78336c4634d8547b3268d6fc1dfd5dae627422a4fb27ec98ab3f554'
            '814141e5866ab251e256eee1840bb2f83ca9db096c32ed6dfac99663a02118aa'
            'e355c51adf059ece821695bdd9a34b5301c14b223d2ae07820151d9b2c0ebfa2'
            '4db025666dee0cfabdafa49be52f61b44ee7e407138b14bd3d3795b589115295'
            '44bfade42d7b155f7430fb0220eea7dbf4f7993ff19d061994d1d3dc36b6be05'
            '9ba9d5e83871a3af135e83b26cc3f99b185083f279f82c917534bc31e3be1863'
            'ce24174eedea7d109eed37b1050ad5bb161fdf889e2420485bdddf159cb0a565'
            'ab4dcb7c68eb72bb84a4e78736362f9e83690a92dfe337912d6263efb32cdac4'
            '433dd118f69808ee156aaabe8d72a80818dd178fa1d6275a64c9ea98a50cc8b9'
            '10b0fe475d6ff864367aac3d26f1ee838eb2aab4a2cfbb849c2b1a4cf09ee0c8'
            'cc771b05c6ccbda5c49782a3782cd81453158254033108b6272bead07fed336a'
            '3537b0e454e099235d8b2ea1c99d339f54094e95ecfd653e8badffdda59259ab'
            '948e44caf8ecafb1de46e4c2a10ed143e906670ab2af327235df89ade99861fd'
            '4ba24969b222530874510c8e88e9e9fa7d559483da2749475472f10abe398a7e'
            '1f93fbc4cd3b2e06b79dd37ad3d0dcfbd8787f9e29e68567e714c2515826f52d'
            '86ce97babdbdc5ac8b7fdd7f6ffb18ff5474d4d52a4588aa5c6af8275d8f4329'
            '64a8435e88d31bd7f7dcc764d23ecfa1555fd6e7aed33f8d9a8525681807fc2e'
            '998cc2f4f40dfa3eaae4b53ad6643e89f80aaac82467db1913a0a4c6e6438af3'
            '2baf0a0912e8861c36c900aaf98633e5b8cf250a6a95d0cea50fb0f9f151857f')

for _submodule in "${_submodules[@]}"; do
  IFS='|' read -r _name _path _repo _url _commit <<< "${_submodule}"
  source+=("${_repo}::git+${_url}#commit=${_commit}")
done

prepare() {
  cd "${pkgname}"

  local _commit _path _repo _submodule

  # Check out the same commits declared in source=() and verified by makepkg.
  for _submodule in "${_submodules[@]}"; do
    IFS='|' read -r _ _path _repo _ _commit <<< "${_submodule}"
    if [[ ! -e "${_path}/.git" ]]; then
      git init --quiet "${_path}"
    fi
    git -C "${_path}" fetch --quiet --no-tags --no-recurse-submodules "${srcdir}/${_repo}" "${_commit}"
    git -C "${_path}" checkout --quiet --detach --force --no-recurse-submodules "${_commit}"
  done

  sed -i \
    '/^# Remove all symbols with GNU strip/,/^\tstrip bin\/opengrep$(EXE)$/d' \
    Makefile

  cd libs/ocaml-tree-sitter-core
  ./configure --prefix /usr
  sed -i \
    -e 's|^PATH := .*|PATH := $(PATH):$(TREESITTER_BINDIR)|' \
    -e 's|^PATH=.*|PATH=$PATH:$TREESITTER_BINDIR|' \
    tree-sitter-config.mk tree-sitter-config.sh
}

_fake_system_package_for_opam() {
  local _package="$1"

  if ! opam list --switch="${pkgname}" --installed --short "${_package}" | grep -Fxq "${_package}"; then
    opam install --switch="${pkgname}" --fake "${_package}"
  fi
}

_fix_atdgen_flags() {
  local _atdgen_version _repo _dune_file
  _atdgen_version="$(opam exec --switch="${pkgname}" -- atdgen -version)"

  # Atdgen 3 and later use standard JSON by default.
  if (( $(vercmp "${_atdgen_version}" 3.0.0) >= 0 )); then
    for _repo in . libs/ocaml-tree-sitter-core; do
      while IFS= read -r -d '' _dune_file; do
        sed -i '/(run atdgen -j /s/ -j-std / /g' "${_repo}/${_dune_file}"
      done < <(git -C "${_repo}" grep -lz -F -e ' -j-std ' -- ':(glob)**/dune')
    done
  fi
}

build() {
  cd "${pkgname}"

  export OPAMROOT="${srcdir}/opam-root"
  export OPAMYES=1
  export OPAMERRLOGLEN=0

  local _switch_stamp= _system_ocamlver
  _system_ocamlver="$(ocamlc -version)"

  if [[ ! -d "${OPAMROOT}" ]]; then
    opam init --bare --disable-sandboxing --no-setup
  fi

  if opam switch list --short | grep -Fxq "${pkgname}"; then
    if [[ -f "${OPAMROOT}/${pkgname}/.opengrep-package-switch" ]]; then
      _switch_stamp="$(<"${OPAMROOT}/${pkgname}/.opengrep-package-switch")"
    fi
    if [[ "$(opam exec --switch="${pkgname}" -- ocamlc -version 2>/dev/null)" != "${_system_ocamlver}" ]] || \
       [[ "${_switch_stamp}" != "${_opam_switch_stamp}" ]]; then
      opam switch remove -y "${pkgname}"
    fi
  fi

  if ! opam switch list --short | grep -Fxq "${pkgname}"; then
    opam switch create "${pkgname}" ocaml-system
  fi

  export OCAMLPATH="${OPAMROOT}/${pkgname}/lib"

  _fake_system_package_for_opam dune
  _fake_system_package_for_opam ocamlbuild

  opam pin --switch="${pkgname}" add -n -k path \
    memprof-limits.dev "${srcdir}/memprof-limits"
  opam pin --switch="${pkgname}" add -n -k path \
    visitors.dev "${srcdir}/visitors"

  opam pin --switch="${pkgname}" add -n -k path memtrace.dev "${srcdir}/memtrace"

  LDFLAGS= OPAMSOLVERTIMEOUT=1200 opam install --switch="${pkgname}" \
    --assume-depexts \
    --ignore-pin-depends \
    --deps-only \
    ./opam/semgrep.opam \
    ./libs/ocaml-tree-sitter-core/tree-sitter.opam

  _fix_atdgen_flags

  printf '%s\n' "${_opam_switch_stamp}" > "${OPAMROOT}/${pkgname}/.opengrep-package-switch"

  opam exec --switch="${pkgname}" -- make core
}

check() {
  cd "${pkgname}"

  local _lang="${LANG-}" _lang_is_set="${LANG+x}" _status

  export OPAMROOT="${srcdir}/opam-root"
  export OPAMYES=1
  export OPAMERRLOGLEN=0
  export OCAMLPATH="${OPAMROOT}/${pkgname}/lib"
  export LANG=C # Needed for e2e and git tests to pass

  # Keep Git's non-repository diagnostic stable across filesystem boundaries.
  if GIT_DISCOVERY_ACROSS_FILESYSTEM=1 opam exec --switch="${pkgname}" -- make core-test; then
    _status=0
  else
    _status=$?
  fi

  if [[ -n "${_lang_is_set}" ]]; then
    export LANG="${_lang}"
  else
    unset LANG
  fi

  return "${_status}"
}

package() {
  cd "${pkgname}"
  install -Dm755 bin/opengrep "${pkgdir}/usr/bin/opengrep"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
