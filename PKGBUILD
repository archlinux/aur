# Maintainer: lod <aur@cyber-anlage.de>

pkgname=orca-slicer-git
pkgver=2.6.0.r33871.3e1f6ed
pkgrel=1
pkgdesc="G-code generator for 3D printers (Bambu, Prusa, Voron, VzBot, RatRig, Creality, etc.)"
arch=('x86_64')
url="https://github.com/OrcaSlicer/OrcaSlicer"
license=('AGPL-3.0-only')
depends=('assimp' 'bash' 'cairo' 'curl' 'dbus' 'draco' 'expat' 'ffmpeg' 'fontconfig' 'gdk-pixbuf2' 'glib2' 'glibc' 'glfw' 'gmp' 'gspell' 
         'gst-plugins-bad-libs' 'gstreamer' 'gtk3' 'hicolor-icon-theme' 'icu' 'libdatachannel' 'libgcc' 'libglvnd' 'libjpeg-turbo'
         'libnoise' 'libpng' 'libspnav' 'libstdc++' 'libx11' 'libxkbcommon' 'mesa' 'mesa-utils' 'mpfr' 'nlopt' 'opencv'
         'onetbb' 'openssl' 'pango' 'python' 'python-matplotlib' 'python-numpy' 'python-shapely' 'python-trimesh' 'qhull' 'uv'
         'wayland' 'webkit2gtk-4.1' 'zlib')
makedepends=('cereal' 'cgal' 'cmake' 'eigen' 'extra-cmake-modules' 'git' 'glew' 'libigl' 'libmspack' 'm4' 'ninja'
             'opencsg' 'pkgconf' 'superlu' 'wayland-protocols')
optdepends=('nvidia-utils: for querying driver version')
options=('!debug' '!emptydirs')
provides=('orca-slicer')
conflicts=('orca-slicer')
source=($pkgname::git+https://github.com/OrcaSlicer/OrcaSlicer.git
        orca-slicer-wrapper.sh
        fixes_boost.patch
        fixes_igl.patch
        fixes_libnoise.patch
        fixes_opencv.patch
        fixes_python.patch
        fixes_qhull.patch
        remove_bundled_libs_from_CMakeLists.patch)
b2sums=('SKIP'
        '25eb7be624db4074fc5840a6904187f9bbf3f8ed96b14430f7fdc8bcc9ebb0ce9ad033fbe1fde51a905baf8f87693ebc33b4c82a9200f561e7b593e5bffab02f'
        'e1fd371a17b0e37e9bff77dffa5750ae38f4dcbf215b803564a3ce590bb6782001b045377e268461102dc73fa7a210413cc8db7df05267758676d67e64cba45e'
        'd6837b59b4e209eac9042644d5ed55cf63080e4662e3314b9fc21e9cf8484f2a86ee52690547c51f09935aecb8aab370939dc6d15ab7b50c871a3a17bfe66ebb'
        '61b301ae2f7d7509f799e67180d7475d9424e508034b11875ece3552aef5d78c44d7611e2187e53199525fb6e88608769351a9f353c1d757c86fe57ecc78e75c'
        '4744568a2f2d8225360177f8acb4b5aebf2cb4fd4cbd31d78dea545fe72fbd647821d2366b159ba49650b44b605bc223bbf95f81777f912366d2fe1cbfc5a849'
        '51bf1cc844bd380287a16bcac9176ad1e0dfdc8a4ae559bf468d752474ae7a0804c300db434d3c9ad1f7bffd71e1fc29abe3f5b5011977a7575734332a266097'
        '029f30d3328ead1ed8784f11529b0132739b74712400de88200e6f1e42de6f1802b45ba6cdb37dbed60baa0a5440e3c8f5ec459006bf3fc8d54974283bcec9d2'
        '793fc3cbf42d3ce14d5036a5ba885c513aca49679f1591b9386f92ad7c5825c5632dbaba51e598fd161160f24f6b5747b78539227048779208dd85da7f27f474')

pkgver() {
  cd $pkgname
  _version=$(sed -n 's/set(SoftFever_VERSION "\([^"]*\)-.*".*/\1/p' version.inc)
  _revision=$(git rev-list --count HEAD)
  _commit=$(git rev-parse --short=7 HEAD)
  printf "%s.r%s.%s" $_version $_revision $_commit
}

prepare() {
  cd $pkgname

  # list of bundled packages to drop
  for _pkg in Assimp Blosc Boost Cereal CGAL CURL DataChannel Draco Eigen EXPAT FFMPEG FREETYPE GLFW GLEW GMP JPEG libnoise MPFR NLopt OpenCSG OpenCV OpenEXR OpenSSL OpenVDB PNG python3 Qhull TBB ZLIB; do
    sed -i -e "s/dep_${_pkg}/\"\"/" -e "s|include(${_pkg}/${_pkg}.cmake)||" deps/CMakeLists.txt
  done

  patch -Np1 -i "${srcdir}"/fixes_opencv.patch
  patch -Np1 -i "${srcdir}"/fixes_libnoise.patch
  patch -Np1 -i "${srcdir}"/fixes_igl.patch
  patch -Np1 -i "${srcdir}"/fixes_boost.patch
  patch -Np1 -i "${srcdir}"/fixes_python.patch
  patch -Np1 -i "${srcdir}"/fixes_qhull.patch
  patch -Np1 -i "${srcdir}"/remove_bundled_libs_from_CMakeLists.patch  # libav/ffmpeg
}

build() {
  cd $pkgname
  export CMAKE_POLICY_VERSION_MINIMUM=3.5

  _jobs=$(nproc)
  if [[ $MAKEFLAGS =~ -j([0-9]+) ]]; then
    _jobs="${BASH_REMATCH[1]}"
  fi
  _mem=$(awk '/MemAvailable/ { printf "%.0f\n", $2 / 1024 / 1024 }' /proc/meminfo)
  if (( _jobs > _mem )); then
    _jobs=$_mem
  fi
  export CMAKE_BUILD_PARALLEL_LEVEL="$_jobs"
  export CXXFLAGS="$CXXFLAGS -I${srcdir}/orca-slicer-git/deps/build/destdir/usr/local/include"
  cmake \
    -G Ninja \
    -S deps \
    -B deps/build \
    -DDESTDIR="$PWD/deps/build/destdir" \
    -DDEP_DOWNLOAD_DIR="$PWD/deps/DL_CACHE" \
    -DDEP_WX_GTK3=ON
  ninja -C deps/build -j1

  cmake \
    -G Ninja \
    -S . \
    -B build \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_FULL_DATAROOTDIR=/usr/share/ \
    -DCMAKE_PREFIX_PATH="$PWD/deps/build/destdir/usr/local" \
    -Dlibigl_DIR=/usr/lib/cmake/igl \
    -DEigen3_DIR=/usr/lib/cmake/eigen3 \
    -DOPENVDB_FIND_MODULE_PATH=/usr/lib/cmake/OpenVDB \
    -DOpenVDB_openvdb_LIBRARY=/usr/lib/libopenvdb.so \
    -DOpenVDB_INCLUDE_DIR=/usr/include \
    -DORCA_BUNDLED_UV_EXECUTABLE=/usr/bin/uv \
    -DSLIC3R_STATIC=1 \
    -DORCA_TOOLS=1 \
    -DSLIC3R_FHS=1 \
    -DSLIC3R_GTK=3
  ninja -C build -j"$_jobs"

  # add localizations
  ./scripts/run_gettext.sh --full
}

package() {
  cd $pkgname
  DESTDIR="$pkgdir" ninja -C build install
  install -d "$pkgdir/usr/lib/OrcaSlicer/"
  mv "$pkgdir/usr/bin/orca-slicer" "$pkgdir/usr/lib/OrcaSlicer/"
  install -Dm755 ../orca-slicer-wrapper.sh "$pkgdir/usr/bin/orca-slicer"
  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/OrcaSlicer/LICENSE"
  rm -rf "$pkgdir/usr/LICENSE.txt"
}
