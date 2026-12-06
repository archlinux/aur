# Maintainer: redxherring
# Update instructions (stolen from aur.archlinux.org/cgit/aur.git/tree/PKGBUILD?h=open-webui-desktop-bin):
#   1. Update pkgver to the new version
#   2. Update sha512sums_x86_64 (run: updpkgsums)
#   3. Regenerate .SRCINFO (run: makepkg --printsrcinfo > .SRCINFO)
#   4. Build and test (run: makepkg -sf)
_pkgname=radiance-inference
pkgname=${_pkgname}-git
pkgver=2.6.0.r1325
# Three local patches, all three still unfixed at main tip 9daa52a9 ("Radiance 2.6.0"
# 63965a4e plus one docs-only commit):
#   0013 arch/inkling2 format-security -- nm.f(names[s]) (inkling2.cpp:693) hands
#     a non-literal format with no varargs to the printf-attributed Names::f
#     (arch/common/rad_arch.h:381); fatal under makepkg.conf's -Werror=format-security.
#     Upstream took this exact fix at e3d80ac8, which is why the old 0013 was
#     dropped on Dec 3 -- but e3d80ac8 is not an ancestor of main, so the defect
#     survived 2.6.0 and the patch still applies at the same line.
#   0014 libr4d/r4d_selftest include order -- ../tests/selftest_util.h pulls
#     <hip/hip_runtime.h> in above <chrono>, and on a GCC host hip's
#     amd_detail/host_defines.h #defines __noinline__ to nothing, so libstdc++ 16's
#     /usr/include/c++/16/format:4550 no longer parses. r4d_selftest is built and
#     installed regardless of RAD_BUILD_TESTS=OFF (libr4d/CMakeLists.txt:260,268),
#     so this TU is in this package.
#   0015 arch/qwenimageeditplus format-security -- new in 2.6.0: decl_probe's lambda
#     does nm.f(suffix) (qwenimageeditplus.cpp:283), the same non-literal format with
#     no varargs, so the new plugin hits the same fatal warning. Kept as its own patch
#     rather than folded into 0013 so each site drops independently upstream.
pkgrel=1
pkgdesc="C++20 LLM inference server for AMD GPUs (primarily gfx1201) with OpenAI-compatible HTTP API (git HEAD)"
arch=('x86_64')
url="https://codeberg.org/StillDeadcode/radiance"
license=('Apache-2.0')
depends=('gcc-libs' 'glibc' 'ffmpeg' 'rocm-hip-runtime' 'openblas')
makedepends=('git' 'cmake' 'ninja' 'openblas' 'rocm-hip-sdk')
optdepends=('curl: hfget.sh model-download helper (/usr/libexec/radiance/hfget.sh)'
            'jq: hfget.sh'
            'python3: rad-export tool (/usr/bin/rad-export)')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
backup=('etc/radiance/radiance.yaml'
        'etc/radiance/radiance.env')
install=${pkgname}.install
options=('!lto' '!debug')
source=("${_pkgname}::git+${url}.git#branch=main"
        radiance.service
        radiance.yaml
        radiance.env
        0013-fix-inkling2-format-security.patch
        0014-fix-r4d-selftest-chrono-order.patch
        0015-fix-qwenimageeditplus-format-security.patch)
sha256sums=('SKIP'
            'c903669f221faea09545b70525f780001d73648c66cfc472ac9b23df23956400'
            'f03e9c85f9540527b2d1a756238fb3dd25c1e4718c78b48eb0e0ef8b3313c9e5'
            'b688df0cef638cb046daa901c0d1861441fa9f23a0932a51a816977c0d5e5fd5'
            '202701f5843f25325945528a2ed128672df5f5862e599c407130ee50ba739c4f'
            '8fe4573ae3b8bff29d03b3a509abc9800578fabf09e802c9be120b8563d764ae'
            '62ad50399093aa15de698e852249e16feced4d1a73c2628158b30c842d0ca62e')

# Edit for other hardware: run `offload-arch`.
_hip_archs='gfx1201'

pkgver() {
  cd "${srcdir}/${_pkgname}"
  # Upstream tags are stale (newest is v1.3.0; releases are "radiance X.Y.Z" commits),
  # so git describe regresses below the 1.x pkgver shipped pre-2.0.0 (v1.3.0-843 at
  # the 2.0.0 commit reads as a downgrade). Derive from the project() version, which
  # upstream bumps per release (2.0.0 at ddcb9c6), plus the commit count.
  _basever=$(grep -m1 '^project(' CMakeLists.txt | grep -oE '[0-9]+\.[0-9]+\.[0-9]+' | head -1)
  printf "%s.r%s" "${_basever}" "$(git rev-list --count HEAD)"
}

prepare() {
  cd "${srcdir}/${_pkgname}"
  # The .patch files live beside the PKGBUILD, NOT in a patches/ subdir: makepkg
  # strips any directory prefix from a local source entry (get_filename keeps the
  # basename) and resolves it against $startdir/$SRCDEST only.
  # Their labels are a/<path> against this directory, hence -p1 (the release
  # package's copies are labelled a/radiance/... and apply from ${srcdir}; these
  # are regenerated for the git checkout's layout and line numbers).
  # -N keeps a stale patch non-interactive -- there is no tty under makepkg. Patch
  # skips hunks it reads as already applied and exits nonzero, so a fix upstream
  # finally merges stops the build loudly and the patch gets dropped or rebased
  # here, not papered over.
  patch -p1 -N -i "${srcdir}/0013-fix-inkling2-format-security.patch"
  patch -p1 -N -i "${srcdir}/0014-fix-r4d-selftest-chrono-order.patch"
  patch -p1 -N -i "${srcdir}/0015-fix-qwenimageeditplus-format-security.patch"
}

build() {
  cd "${srcdir}/${_pkgname}"
  # VOPD pairing off (upstream default): stock clang 24 is nondeterministic with it on; see cmake/RadAddPlugin.cmake in-tree.
  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DRAD_WITH_HIP=ON \
    -DRAD_GPU_TARGETS="${_hip_archs}" \
    -DRAD_WITH_FFMPEG=ON \
    -DRAD_BUILD_TESTS=OFF \
    -DRAD_HIP_VOPD_REPEATABLE=OFF
  cmake --build build --parallel
}

package() {
  cd "${srcdir}/${_pkgname}"
  DESTDIR="${pkgdir}" cmake --install build
  # upstream install rules miss data/recipes/*.recipe (Dockerfile lines 204-205 replicate this)
  install -d "${pkgdir}/usr/share/radiance/recipes"
  install -m644 data/recipes/*.recipe -t "${pkgdir}/usr/share/radiance/recipes/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"

  install -Dm644 "${srcdir}/radiance.service" "${pkgdir}/usr/lib/systemd/system/radiance.service"
  # 2.0.0: the server reads all settings from radiance.yaml (CLI flags are refused).
  # The YAML ships 0644 - with server.api-key-env it carries no secret - and the
  # directory ships 0755 so local users can actually read it. radiance.env is the
  # single 0600 EnvironmentFile: the API key plus the optional engine knobs, so it
  # ships root-only: 0644 would leak the key to every local user. The unit has no
  # User= and PID 1 reads EnvironmentFile as root, so 0600 costs nothing; the env
  # file's protection comes from its own mode, not from the directory.
  install -d -m755 "${pkgdir}/etc/radiance"
  install -Dm644 "${srcdir}/radiance.yaml"    "${pkgdir}/etc/radiance/radiance.yaml"
  install -Dm600 "${srcdir}/radiance.env"     "${pkgdir}/etc/radiance/radiance.env"
  # /srv/models/rad: our server.download-dir and upstream's model dir (README:77).
  # ReadWritePaths= needs it to exist (it does not create paths); hfget.sh mkdir -p's
  # below it. The service runs as root (no User=), so root:root; 0755 - published
  # weights are public and UMask=0077 makes fetched files root-only anyway.
  install -d -m755 "${pkgdir}/srv/models/rad"
}
