# Maintainer: Yakov Till <yakov.till@gmail.com>
# Contributor: Pierre Lalet <pierre@droids-corp.org>

pkgbase='miasm-git'
pkgname=('python-miasm-git')
pkgver=0.1.5.r122.gdf358f7
pkgrel=3
pkgdesc='Python reverse engineering framework: disassembler, emulator, symbolic execution'
arch=('x86_64')
url='https://github.com/cea-sec/miasm'
license=('GPL-2.0-or-later')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-parameterized')
depends=('python' 'python-future' 'python-pyparsing')
optdepends=('python-llvmlite: LLVM JIT engine and LLVM IR bridge'
            'python-pycparser: C type parsing support'
            'python-z3-solver: constraint solving and SMT translation'
            'python-graphviz: dot export of intermediate representation graphs'
            'python-pycryptodome: hash primitives for Windows API emulation'
            'python-pillow: render interval sets as images')
provides=('python-miasm')
conflicts=('python-miasm')
source=("git+https://github.com/cea-sec/miasm.git"
        '0001-jitter-fix-PyLong-sign-check-for-Python-3.12.patch')
sha256sums=('SKIP'
            'cf55422f167529e5a185e7bd2fa2596bd821597fc9059e7c44451277a090a6b2')

pkgver() {
	cd "${srcdir}/miasm"
	git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	cd "${srcdir}/miasm"
	# Python 3.12 replaced the PyLong sign/size layout and forbids Py_SIZE() on
	# ints: the jitter's int-argument macro trips the interpreter assertion in
	# builds without NDEBUG (aborting on the first add_memory_page call) and
	# reads a non-sign field otherwise.
	patch -Np1 -i "${srcdir}/0001-jitter-fix-PyLong-sign-check-for-Python-3.12.patch"
}

build() {
	cd "${srcdir}/miasm"
	# the jitter's C extensions are what makes the package arch-dependent;
	# fail here instead of silently building a python-only install
	MIASM_REQUIRE_JIT=1 python -m build --wheel --no-isolation
}

check() {
	cd "${srcdir}/miasm"
	local _checkroot="${srcdir}/checkroot"
	python -m installer --destdir="${_checkroot}" dist/*.whl
	# llvm tests need python-llvmlite (optional dep), long tests run minutes
	# each on the python jitter and the qemu tests replay the full ISA matrix
	cd test
	PYTHONPATH="${_checkroot}$(python -c 'import sysconfig; print(sysconfig.get_path("platlib"))')" \
		python test_all.py -t long,llvm,qemu
}

package_python-miasm-git() {
	cd "${srcdir}/miasm"
	python -m installer --destdir="${pkgdir}" dist/*.whl
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
