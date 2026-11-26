# Maintainer: redxherring
# Update instructions (stolen from aur.archlinux.org/cgit/aur.git/tree/PKGBUILD?h=open-webui-desktop-bin):
#   1. Update pkgver to the new version
#   2. Update sha512sums_x86_64 (run: updpkgsums)
#   3. Regenerate .SRCINFO (run: makepkg --printsrcinfo > .SRCINFO)
#   4. Build and test (run: makepkg -sf)
_pkgname=radiance-inference
pkgname=${_pkgname}-git
pkgver=2.3.0.r1211
# pkgrel 2: ships 0013-fix-inkling2-format-security.patch on base 3b13fd32
# ("radiance 2.3.0") — the one-line -Werror=format-security fix in arch/inkling2
# that upstream has not merged yet. Without it the package does not build at
# main tip under Arch's hardening flags (inkling2.cpp:685 passes a plain name to
# the printf-attributed Names::f with no format arguments). NB: makepkg runs
# prepare() BEFORE pkgver(), so pkgver carries the +1 patch commit (r1211 =
# 1210 on main + 1); and when upstream moves, makepkg's pkgver rewrite resets
# pkgrel to 1 — re-set it to 2 on rebuilds so `pacman -Q` keeps distinguishing
# the patched build. Drop the patch once upstream merges it.
pkgrel=2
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
        0013-fix-inkling2-format-security.patch)
sha256sums=('SKIP'
            'c903669f221faea09545b70525f780001d73648c66cfc472ac9b23df23956400'
            'f03e9c85f9540527b2d1a756238fb3dd25c1e4718c78b48eb0e0ef8b3313c9e5'
            'a0310c047f107a493c275e5e92b896785238f8dbcc5319efca86ac537885c3ac'
            'ecede84e9cf10a0248f4e9460f1a523f0905a2f7e760bbff866c7d5c559e2db8')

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
  # git am needs an identity for the merge commits --3way may produce.
  git config user.email "packaging@localhost"
  git config user.name "makepkg"
  # The 00??-*.patch files live beside the PKGBUILD, NOT in a patches/ subdir:
  # makepkg strips any directory prefix from local source entries (get_filename
  # keeps only the basename) and resolves them against $startdir/$SRCDEST only,
  # so a "patches/..." entry fails with "not found in the build directory".
  # Loud failure is intended -- no fallback: a conflict means upstream moved
  # under the patch, and it must be rebased in the dev clone or dropped once
  # upstream merges it, not papered over here.
  git am --3way "${srcdir}"/0013-*.patch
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
  # The YAML ships 0644 - with server.api-key-env it carries no secret. radiance.env
  # is the single 0600 EnvironmentFile: the API key plus the optional engine knobs,
  # so it ships root-only: 0644 would leak the key to every local user. The unit has
  # no User= and PID 1 reads EnvironmentFile as root, so 0600 costs nothing. -D would
  # create /etc/radiance 0755; create it first at 0750 so the directory is not
  # traversable either.
  install -d -m750 "${pkgdir}/etc/radiance"
  install -Dm644 "${srcdir}/radiance.yaml"    "${pkgdir}/etc/radiance/radiance.yaml"
  install -Dm600 "${srcdir}/radiance.env"     "${pkgdir}/etc/radiance/radiance.env"
  # /srv/models/rad: our server.download-dir and upstream's model dir (README:77).
  # ReadWritePaths= needs it to exist (it does not create paths); hfget.sh mkdir -p's
  # below it. The service runs as root (no User=), so root:root; 0755 - published
  # weights are public and UMask=0077 makes fetched files root-only anyway.
  install -d -m755 "${pkgdir}/srv/models/rad"
}
