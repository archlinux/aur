# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=blutter-git
pkgver=r113.4a60ac6
pkgrel=1
pkgdesc='Flutter/Dart reverse engineering tool — disassembles libapp.so with symbol recovery and Frida script generation'
arch=('any')
url='https://github.com/worawit/blutter'
license=('MIT')
depends=(
    'capstone'
    'cmake'
    'gcc'
    'icu'
    'git'
    'ninja'
    'pkgconf'
    'python'
    'python-pyelftools'
    'python-requests'
)
provides=('blutter')
conflicts=('blutter')
optdepends=('python-capstone: for scripts/extract_libflutter_functions.py')
# Upstream publishes no releases or tags.
source=('git+https://github.com/worawit/blutter.git')
sha256sums=('SKIP')

pkgver() {
    cd blutter
    printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd blutter

    # Redirect all mutable state (Dart SDK clones, builds, cached binaries)
    # from the install tree to ~/.cache/blutter/ so the package lives
    # cleanly in /usr/ while runtime compilation goes to user space.
    sed -i \
        -e "/^SCRIPT_DIR/a\\
CACHE_DIR = os.path.join(os.environ.get('XDG_CACHE_HOME', os.path.join(os.path.expanduser('~'), '.cache')), 'blutter')\\
os.makedirs(CACHE_DIR, exist_ok=True)" \
        -e "s|^BIN_DIR = .*|BIN_DIR = os.path.join(CACHE_DIR, 'bin')|" \
        -e "s|^PKG_INC_DIR = .*|PKG_INC_DIR = os.path.join(CACHE_DIR, 'packages', 'include')|" \
        -e "s|^PKG_LIB_DIR = .*|PKG_LIB_DIR = os.path.join(CACHE_DIR, 'packages', 'lib')|" \
        -e "s|^BUILD_DIR = .*|BUILD_DIR = os.path.join(CACHE_DIR, 'build')|" \
        blutter.py

    sed -i \
        -e "/^SCRIPT_DIR/a\\
CACHE_DIR = os.path.join(os.environ.get('XDG_CACHE_HOME', os.path.join(os.path.expanduser('~'), '.cache')), 'blutter')\\
os.makedirs(CACHE_DIR, exist_ok=True)" \
        -e "s|^SDK_DIR = .*|SDK_DIR = os.path.join(CACHE_DIR, 'dartsdk')|" \
        -e "s|^BUILD_DIR = .*|BUILD_DIR = os.path.join(CACHE_DIR, 'build')|" \
        dartvm_fetch_build.py

    # install() installs to DST_DIR, so rewriting CMAKE_INSTALL_PREFIX alone
    # leaves the binary going to the read-only source tree.
    sed -i \
        -e 's|set(CMAKE_INSTALL_PREFIX "${PROJECT_SOURCE_DIR}/../bin"|set(CMAKE_INSTALL_PREFIX "${BLUTTER_CACHE_DIR}/bin"|' \
        -e 's|cmake_path(SET DST_DIR NORMALIZE "${PROJECT_SOURCE_DIR}/../bin")|cmake_path(SET DST_DIR NORMALIZE "${BLUTTER_CACHE_DIR}/bin")|' \
        -e 's|find_package(${DARTLIB} REQUIRED PATHS "${PROJECT_SOURCE_DIR}/../packages")|find_package(${DARTLIB} REQUIRED PATHS "${BLUTTER_CACHE_DIR}/packages")|' \
        -e 's|get_filename_component(FRIDA_TEMPLATE_DIR "${PROJECT_SOURCE_DIR}/../scripts/" ABSOLUTE)|set(FRIDA_TEMPLATE_DIR "${BLUTTER_DATA_DIR}/scripts")|' \
        blutter/CMakeLists.txt

    sed -i \
        's|set(CMAKE_INSTALL_PREFIX "${PROJECT_SOURCE_DIR}/../../packages"|set(CMAKE_INSTALL_PREFIX "${BLUTTER_CACHE_DIR}/packages"|' \
        scripts/CMakeLists.txt

    sed -i \
        "s|'-DCMAKE_BUILD_TYPE=Release', '--log-level=NOTICE'\]|'-DCMAKE_BUILD_TYPE=Release', f'-DBLUTTER_CACHE_DIR={CACHE_DIR}', f'-DBLUTTER_DATA_DIR={SCRIPT_DIR}', '--log-level=NOTICE']|" \
        blutter.py

    sed -i \
        "s|'-DCMAKE_BUILD_TYPE=Release', '--log-level=NOTICE'\]|'-DCMAKE_BUILD_TYPE=Release', f'-DBLUTTER_CACHE_DIR={CACHE_DIR}', '--log-level=NOTICE']|" \
        dartvm_fetch_build.py

    # A sed that stops matching upstream is a silent no-op, which would ship a
    # package whose runtime build writes into the read-only install tree.
    grep -qF "BIN_DIR = os.path.join(CACHE_DIR, 'bin')" blutter.py &&
    grep -qF "PKG_INC_DIR = os.path.join(CACHE_DIR, 'packages', 'include')" blutter.py &&
    grep -qF "PKG_LIB_DIR = os.path.join(CACHE_DIR, 'packages', 'lib')" blutter.py &&
    grep -qF "BUILD_DIR = os.path.join(CACHE_DIR, 'build')" blutter.py &&
    grep -qF "f'-DBLUTTER_CACHE_DIR={CACHE_DIR}'" blutter.py &&
    grep -qF "f'-DBLUTTER_DATA_DIR={SCRIPT_DIR}'" blutter.py &&
    grep -qF "SDK_DIR = os.path.join(CACHE_DIR, 'dartsdk')" dartvm_fetch_build.py &&
    grep -qF "BUILD_DIR = os.path.join(CACHE_DIR, 'build')" dartvm_fetch_build.py &&
    grep -qF "f'-DBLUTTER_CACHE_DIR={CACHE_DIR}'" dartvm_fetch_build.py &&
    grep -qF 'set(CMAKE_INSTALL_PREFIX "${BLUTTER_CACHE_DIR}/bin"' blutter/CMakeLists.txt &&
    grep -qF 'cmake_path(SET DST_DIR NORMALIZE "${BLUTTER_CACHE_DIR}/bin")' blutter/CMakeLists.txt &&
    grep -qF 'find_package(${DARTLIB} REQUIRED PATHS "${BLUTTER_CACHE_DIR}/packages")' blutter/CMakeLists.txt &&
    grep -qF 'set(FRIDA_TEMPLATE_DIR "${BLUTTER_DATA_DIR}/scripts")' blutter/CMakeLists.txt &&
    grep -qF 'set(CMAKE_INSTALL_PREFIX "${BLUTTER_CACHE_DIR}/packages"' scripts/CMakeLists.txt ||
        { error 'a prepare() rewrite no longer matches upstream'; return 1; }
}

check() {
    cd blutter
    python3 blutter.py --help > /dev/null
    python3 -c 'import dartvm_fetch_build, extract_dart_info'
}

package() {
    cd blutter

    install -d "${pkgdir}/usr/lib/blutter"
    cp -a blutter.py dartvm_fetch_build.py extract_dart_info.py "${pkgdir}/usr/lib/blutter/"
    cp -a blutter/ "${pkgdir}/usr/lib/blutter/blutter"
    cp -a scripts/ "${pkgdir}/usr/lib/blutter/scripts"

    # Upstream's entry point is blutter.py; expose it on PATH under both names.
    chmod 755 "${pkgdir}/usr/lib/blutter/blutter.py"
    install -d "${pkgdir}/usr/bin"
    ln -s ../lib/blutter/blutter.py "${pkgdir}/usr/bin/blutter"
    ln -s ../lib/blutter/blutter.py "${pkgdir}/usr/bin/blutter.py"

    rm "${pkgdir}/usr/lib/blutter/scripts/init_env_win.py"

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
