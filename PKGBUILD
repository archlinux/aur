# Maintainer: redxherring
# Update instructions (stolen from aur.archlinux.org/cgit/aur.git/tree/PKGBUILD?h=open-webui-desktop-bin):
#   1. Update pkgver to the new version
#   2. Update sha512sums_x86_64 (run: updpkgsums)
#   3. Regenerate .SRCINFO (run: makepkg --printsrcinfo > .SRCINFO)
#   4. Build and test (run: makepkg -sf)
_pkgname=radiance-inference
pkgname=${_pkgname}-git
pkgver=2.4.1.r1323
# No patches: upstream merged the inkling2 -Werror=format-security fix, so the
# old 0013-*.patch is obsolete at this tip (it fails to apply) and was dropped.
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
        radiance.env)
sha256sums=('SKIP'
            'c903669f221faea09545b70525f780001d73648c66cfc472ac9b23df23956400'
            'f03e9c85f9540527b2d1a756238fb3dd25c1e4718c78b48eb0e0ef8b3313c9e5'
            'b688df0cef638cb046daa901c0d1861441fa9f23a0932a51a816977c0d5e5fd5')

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
