# Maintainer: Milad Alizadeh (git@mil.ad)
_pkgname=sioyek
pkgname="${_pkgname}-supernote"
pkgver=r2112.426f2d29
pkgrel=1
pkgdesc="A PDF viewer designed for reading research papers and technical books with Supernote .mark file support."
arch=("x86_64" "i686" "aarch64" "armv7h" "armv6h")
url="https://github.com/mil-ad/sioyek"
license=("GPL3")
# mupdf is vendored: its SONAME encodes the minor version (libmupdf.so.28.3),
# so every system mupdf point release breaks a dynamically linked sioyek.
# Run ./update-mupdf.sh to pick up mupdf security fixes.
_mupdfver=1.28.7
depends=(qt6-wayland qt6-speech qt6-declarative qt6-svg sqlite3 zlib harfbuzz)
makedepends=("cmake" "git" "qt6-tools")
provides=("sioyek")
conflicts=("sioyek-git" "sioyek")
source=("git+https://github.com/mil-ad/sioyek.git#branch=milad-fork"
        "https://mupdf.com/downloads/archive/mupdf-${_mupdfver}-source.tar.gz")
sha512sums=('SKIP'
            '525f1fb4e1a6f0e3c333fadfa4dc96ea68fd4b4fe69d667cda2247146bdbd9a3a2b0b4e550c7f773a5901523d52044b6da4bd6e0b9597e92bf87b9823d0407c0')

pkgver() {
  cd "${srcdir}/${_pkgname}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  # CMakeLists.txt wants the mupdf submodule at mupdf/. The release tarball
  # stands in for it: it ships thirdparty/ populated, so no recursive fetch.
  rm -rf "${srcdir}/${_pkgname}/mupdf"
  mv "${srcdir}/mupdf-${_mupdfver}-source" "${srcdir}/${_pkgname}/mupdf"
}

build() {

  # As upstream's build_linux.sh, minus the apps sioyek doesn't need
  # (dropping them also keeps libX11/freeglut out of makedepends).
  # Default build=release puts the .a files in mupdf/build/release, which
  # is where the fork's CMakeLists.txt looks for them.
  make -C "${srcdir}/${_pkgname}/mupdf" \
    USE_SYSTEM_HARFBUZZ=yes \
    HAVE_X11=no \
    HAVE_GLUT=no \
    -j"$(nproc)" \
    libs libmupdf-threads

  cmake -B build -S "${srcdir}/${_pkgname}" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_PREFIX_PATH=/usr/lib/cmake/Qt6 \
    -DCMAKE_INSTALL_RPATH_USE_LINK_PATH=TRUE
  cmake --build build

  # Vendoring is pointless if we ship a binary that still needs system mupdf.
  if ldd build/sioyek | grep -q libmupdf; then
    echo "error: sioyek is still linked against the system libmupdf" >&2
    ldd build/sioyek | grep libmupdf >&2
    return 1
  fi
}

package() {
  install -dm755 "${pkgdir}/usr/bin"
  install -dm755 "${pkgdir}/usr/share/${_pkgname}"
  install -dm755 "${pkgdir}/usr/share/applications"
  install -dm755 "${pkgdir}/usr/share/pixmaps/"

  install -Dm755 "build/sioyek" "${pkgdir}/usr/bin/sioyek"

  cd "${srcdir}/${_pkgname}"

  install -Dm644 "resources/sioyek.desktop" "${pkgdir}/usr/share/applications/sioyek.desktop"
  # sioyek is built with LINUX_STANDARD_PATHS, so it reads the defaults from
  # /usr/share/sioyek; users override them via prefs_user.config in ~/.config.
  install -Dm644 "pdf_viewer/keys.config" "${pkgdir}/usr/share/${_pkgname}/keys.config"
  install -Dm644 "pdf_viewer/prefs.config" "${pkgdir}/usr/share/${_pkgname}/prefs.config"

  cp -r "pdf_viewer/shaders" "${pkgdir}/usr/share/${_pkgname}/"
  install -Dm644 "tutorial.pdf" "${pkgdir}/usr/share/${_pkgname}/tutorial.pdf"

  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
  install -Dm644 "resources/sioyek-icon-linux.png" "${pkgdir}/usr/share/pixmaps/"

  # Install man page if it exists
  if [ -f "resources/sioyek.1" ]; then
    install -Dm644 "resources/sioyek.1" "${pkgdir}/usr/share/man/man1/sioyek.1"
  fi
}
