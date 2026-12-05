# Maintainer: Yakov Till <yakov.till@gmail.com>

_pyname=angr
# angr pins its own z3-solver release and the wheel's DT_NEEDED names that
# release's soname, so this must equal the z3-solver pin in angr's own metadata
# (z3-solver==5.4.1.0 for 10.0.8) or the Rust extension cannot load.
_z3ver=5.4.1.0
pkgname=python-${_pyname}-bin
pkgver=10.0.8
pkgrel=1
pkgdesc='A powerful and user-friendly binary analysis platform (prebuilt)'
arch=('x86_64' 'aarch64')
url="https://github.com/${_pyname}/${_pyname}"
license=('BSD-2-Clause' 'MIT')
depends=(
  'python'
  'python-angr-data'
  'python-archinfo'
  'python-cachetools'
  'python-capstone'
  'python-cffi'
  'python-cle'
  'python-cxxheaderparser'
  'python-gitpython'
  'python-lmdb'
  'python-msgspec'
  'python-mulpyplexer'
  'python-networkx'
  'python-platformdirs'
  'python-protobuf'
  'python-psutil'
  'python-pycparser'
  'python-pydemumble'
  'python-pypcode'
  'python-pyvex'
  'python-rich'
  'python-sortedcontainers'
  'python-typing_extensions'
)
# angr guards every one of these imports itself: they cover its optional extras plus the
# interactive debugger hook, so the package works without any of them. pydantic-ai has no
# package in the repos or the AUR, so the llm extra is deliberately unlisted.
optdepends=(
  'ipython: BP_IPYTHON debugger hook'
  'python-keystone: assembling shellcode (angr.load_shellcode, arch.asm)'
  'python-opentelemetry-api: tracing support'
  'python-pydantic: LLM feature models'
  'python-sqlalchemy: saving and loading projects (angrdb)'
  'python-unicorn: alternative unicorn engine backend'
)
makedepends=('patchelf' 'python-installer')
provides=("python-${_pyname}")
conflicts=("python-${_pyname}")
options=('!strip' '!debug')

# The wheel is a prebuilt binary: its Rust extension carries a hard DT_NEEDED on
# libz3.so.5.3, and angr opens that same library itself from the z3-solver wheel's own lib
# directory. Arch packages z3-solver as Python files only and keeps the library in the
# separate z3 package, whose soname is libz3.so.4.16 — neither the path nor the version is
# available. Carry the exact library angr was built against inside the package, reached
# through an $ORIGIN rpath; see 0002. Pointing the extension at the system 4.16 instead
# makes the basic paths work, but a solver answering from a different major version is a
# silent-wrong-answer risk, so the matching library is bundled rather than substituted.
# python-z3-solver is therefore not a dependency: angr never imports the z3 module, it only
# used find_spec to locate that library, and 0002 removes even that.
_pypi='https://files.pythonhosted.org/packages'
noextract=('angr.whl' 'z3.whl')
source=(
  "z3-solver-${_z3ver}.tar.gz::${_pypi}/27/8c/2cc9dd43c7a06dd3842a286ad92db7f5a03d3b3fbaf57a2ba9462272897a/z3_solver-${_z3ver}.tar.gz"
  '0001-pycparser-3.12-token-stream.patch'
  '0002-z3-library-path-fallback.patch'
)
source_x86_64=(
  "angr.whl::${_pypi}/10/ba/18ba3e6839d043663417c4e11450bc45c84b5b95c127b018c6a0d00f6067/${_pyname}-${pkgver}-cp312-abi3-manylinux_2_28_x86_64.whl"
  "z3.whl::${_pypi}/04/bd/0f7c575074092d7606751245a1e3577cf5ab922c2a59389f39c4f037c749/z3_solver-${_z3ver}-py3-none-manylinux_2_27_x86_64.whl"
)
source_aarch64=(
  "angr.whl::${_pypi}/f3/08/8420d499556b258b67809dba7e26798c9e69112652be23ef9135bd9a8efa/${_pyname}-${pkgver}-cp312-abi3-manylinux_2_28_aarch64.whl"
  "z3.whl::${_pypi}/bc/74/b35af120d12a6a6d9f63bb607e0251b15f86f08843e6728c801973925055/z3_solver-${_z3ver}-py3-none-manylinux_2_38_aarch64.whl"
)

latestver() {
  curl -fsSL "https://pypi.org/pypi/${_pyname}/json" | jq -r '.info.version'
}

prepare() {
  mkdir -p _angr _z3
  bsdtar -xf "${srcdir}/angr.whl" -C _angr
  bsdtar -xf "${srcdir}/z3.whl" -C _z3

  patch -d _angr -p1 -i "${srcdir}/0001-pycparser-3.12-token-stream.patch"
  patch -d _angr -p1 -i "${srcdir}/0002-z3-library-path-fallback.patch"

  # libz3.so is a symlink in the wheel; ship only the soname and link it in package() so the
  # 28 MiB library is not duplicated by the wheel re-pack.
  install -d _angr/angr/_z3lib
  install -m755 "_z3/z3/lib/libz3.so.${_z3ver%.*.*}" _angr/angr/_z3lib/
  patchelf --set-rpath '$ORIGIN/_z3lib' _angr/angr/rustylib.abi3.so
}

check() {
  # Exercise the prepared tree the package is built from: solving proves the bundled z3
  # actually answers, CFGFast proves the Rust extension loaded and ran.
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="${srcdir}/_angr" python - <<'EOF'
import angr, claripy

x = claripy.BVS("x", 32)
solver = claripy.Solver()
solver.add(claripy.And(x > 100, x < 110, x % 5 == 0))
values = [int(v) for v in solver.eval(x, 2)]
assert values and all(100 < v < 110 and v % 5 == 0 for v in values), values

project = angr.Project("/bin/true", auto_load_libs=False)
functions = project.analyses.CFGFast(normalize=True).kb.functions
assert len(functions) > 10, len(functions)

print(f"{angr.__version__}: solve {[hex(v) for v in values]}, {len(functions)} functions in /bin/true")
EOF
}

package() {
  local _wheel="${_pyname}-${pkgver}-cp312-abi3-linux_${CARCH}.whl"

  # installer validates a wheel filename and refuses an unpacked directory, so re-pack the
  # patched tree under its PEP 427 name. Clean arc names matter: a "./" prefix hides the
  # dist-info from installer's checks.
  python - "${srcdir}/_angr" "${srcdir}/${_wheel}" <<'EOF'
import pathlib, sys, zipfile

source, target = pathlib.Path(sys.argv[1]), sys.argv[2]
with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
    for path in sorted(source.rglob("*")):
        archive.write(path, path.relative_to(source).as_posix())
EOF

  python -m installer --destdir="${pkgdir}" "${srcdir}/${_wheel}"

  install -Dm644 "${srcdir}/_angr/${_pyname}-${pkgver}.dist-info/licenses/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/z3_solver-${_z3ver}/core/LICENSE.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/z3-LICENSE.txt"
}
sha256sums=('f2c745d1623128400c208d875fba741ccd88f061cb89b5661a9f2169eb24b110'
            '3b2d6ff7ad82567ea9ecbb5a9fb8a9da02e4a414ebb2bb0fa3da7d293f4750db'
            'ea6721a385ef24ca0c646a75cfbafba89a13b9c497316c64576b772666d41ee3')
sha256sums_x86_64=('ef920b31a42335dea09030eeb9f78a8582112d80177fa364ee021cc596464af6' 'e680ce083683abca5d07c3e55c2f620ff9a29cb91c548eeeea27ae29e8060522')
sha256sums_aarch64=('497cd47ee22ca1293272a2f4a5930d33a78480d1b11ee0c4210b3bf1233b478c' 'f056cb9714bb7c56ad7d25d86786b5a42c8a3c80e68b11f39af5f469b5366395')
