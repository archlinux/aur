# Maintainer: jogai <wouter@jogai.nl>
# Design, release steps and maintenance notes: PKGBUILD.md (next to this file).
# Generated blocks are rewritten by packaging/sync-pkgbuild.py; do not edit them by hand.

pkgname=qtgmc-6ui
pkgver=0.4.2
pkgrel=1
pkgdesc="QTGMC deinterlacer for archival video (VapourSynth) with a Qt6 GUI"
arch=(x86_64)
url="https://github.com/jogai/qtgmc-6ui"
# BEGIN generated: licenses (packaging/sync-pkgbuild.py)
license=('GPL-2.0-only' 'Apache-2.0' 'CC-BY-4.0' 'GPL-2.0-or-later' 'GPL-3.0-or-later' 'LGPL-2.1-only' 'LGPL-3.0-only' 'MIT' 'WTFPL')
_extra_licenses=('zimg-1ad1895d5ff0bbe69c61243f9996aede713d1b5f.tar.gz|COPYING|resize2/zimg-COPYING'
                 'graphengine-cb5b2ce13384ec2491f0c37256ea210034799f69.tar.gz|COPYING|resize2/graphengine-COPYING'
                 'graphengine-7bb77a5c062c610e7f44df6a59155cc3ab3e452a.tar.gz|COPYING|znedi3/graphengine-COPYING'
                 'vsxx-11eb026af5517d69e1d3d6258d1b2c2040c508e7.tar.gz|COPYING.LGPLv2.1|znedi3/vsxx-COPYING.LGPLv2.1'
                 'vapoursynth-zig-344caabeae1f4168b69ea6975d6ef244583e7c63.tar.gz|LICENSE|zsmooth/vapoursynth-zig-LICENSE'
                 'adworacz-fftw-579b516e6b39a2a96200d248fc3c96d1ad7d9841.tar.gz|LICENSE|zsmooth/fftw-zig-LICENSE'
                 'fftw-3.3.11.tar.gz|COPYRIGHT|zsmooth/fftw-COPYRIGHT'
                 'vapoursynth_dfttest2_cpu-11.2.0.tar.gz|vs-dfttest2/cpu_source/vectorclass/LICENSE|dfttest2/vectorclass-LICENSE')
# END generated: licenses

# BEGIN generated: plugin-deps (packaging/sync-pkgbuild.py from packaging/plugins/plugins.json)
_plugin_set=all
_plugin_depends=(fftw libgcc libstdc++ glibc llvm22-libs zimg)
_plugin_makedepends=(cmake llvm22 make meson ninja patch)
# END generated: plugin-deps

# Python-level and runtime-loaded deps namcap cannot see: see PKGBUILD.md "namcap".
depends=(
  python
  vapoursynth
  vapoursynth-plugin-bestsource
  ffmpeg
  pyside6
  python-cattrs
  python-numpy
  python-platformdirs
  python-psutil
  python-rich
  python-tomli-w
  python-typing_extensions
  qt6-svg
  hicolor-icon-theme
  bash
  "${_plugin_depends[@]}"
)
makedepends=(
  uv
  python-build
  python-hatchling
  "${_plugin_makedepends[@]}"
)
optdepends=(
  'kvazaar: HEVC encoder for viewing copies (not available through FFmpeg)'
  'sox: high-quality audio resampling/dithering for viewing copies'
)
options=(!debug !lto)  # !lto: plugin build.sh is tested without LTO (per-ISA SIMD kernels)

_venv=/usr/lib/$pkgname/venv
_srcname=$pkgname-$pkgver

# QTGMC6UI_LOCAL_SRC: working-tree tarball instead of the release (packaging/local-build.sh)
if [[ -n ${QTGMC6UI_LOCAL_SRC:-} ]]; then
  source=("$_srcname.tar.gz::file://$QTGMC6UI_LOCAL_SRC")
else
  source=("$_srcname.tar.gz::$url/archive/v$pkgver.tar.gz")
fi
# set by sync-pkgbuild.py --project-sha256 (never updpkgsums)
_project_sha256='3d8e3c51d2e11a8090a1bfb4c9529e2c33110c51d6190c9a27c27c57d8474d23'
sha256sums=("$_project_sha256")

# BEGIN generated: plugin-sources (packaging/sync-pkgbuild.py from packaging/plugins/plugins.json)
source+=('akarin-v1.5.0.tar.gz::https://github.com/Jaded-Encoding-Thaumaturgy/akarin-vapoursynth-plugin/archive/refs/tags/v1.5.0.tar.gz')  # akarin
sha256sums+=('83852c90feef47510b866b8244af035af00ea6b77118b95697eef362266fcb5b')
noextract+=('akarin-v1.5.0.tar.gz')
source+=('resize2-0.5.1.tar.gz::https://github.com/Jaded-Encoding-Thaumaturgy/vapoursynth-resize2/archive/refs/tags/0.5.1.tar.gz')  # resize2
sha256sums+=('54d01057818fd0794218ab43147461f803225eeea55766073b7b9aaa3093fe00')
noextract+=('resize2-0.5.1.tar.gz')
source+=('zimg-1ad1895d5ff0bbe69c61243f9996aede713d1b5f.tar.gz::https://github.com/sekrit-twc/zimg/archive/1ad1895d5ff0bbe69c61243f9996aede713d1b5f.tar.gz')  # resize2
sha256sums+=('264e545f54c8ed564e00ea11865b7e4391563a297dbd3935c611c24a8eee9a46')
noextract+=('zimg-1ad1895d5ff0bbe69c61243f9996aede713d1b5f.tar.gz')
source+=('graphengine-cb5b2ce13384ec2491f0c37256ea210034799f69.tar.gz::https://github.com/sekrit-twc/graphengine/archive/cb5b2ce13384ec2491f0c37256ea210034799f69.tar.gz')  # resize2
sha256sums+=('663bc958094280e3dabfa76a408296a51f5222f56115fd7782eae737edeaa179')
noextract+=('graphengine-cb5b2ce13384ec2491f0c37256ea210034799f69.tar.gz')
source+=('mvutensils-v9.tar.gz::https://github.com/myrsloik/mvutensils/archive/refs/tags/v9.tar.gz')  # mvutensils
sha256sums+=('5b4fa7dc6e6278c3bd2acd15be222e253e47c30cfa898619c2a02effd6de7dff')
noextract+=('mvutensils-v9.tar.gz')
source+=('znedi3-r3.3.tar.gz::https://github.com/sekrit-twc/znedi3/archive/refs/tags/r3.3.tar.gz')  # znedi3
sha256sums+=('206ac0e98f6152a7dc852e004c00c4294900deea77a6b53102e6e5d50e78f77c')
noextract+=('znedi3-r3.3.tar.gz')
source+=('graphengine-7bb77a5c062c610e7f44df6a59155cc3ab3e452a.tar.gz::https://github.com/sekrit-twc/graphengine/archive/7bb77a5c062c610e7f44df6a59155cc3ab3e452a.tar.gz')  # znedi3
sha256sums+=('8a73a9ee1cbb2e62e182b0501365d71969165157e8ef6308cf76e2e053e44102')
noextract+=('graphengine-7bb77a5c062c610e7f44df6a59155cc3ab3e452a.tar.gz')
source+=('vsxx-11eb026af5517d69e1d3d6258d1b2c2040c508e7.tar.gz::https://github.com/sekrit-twc/vsxx/archive/11eb026af5517d69e1d3d6258d1b2c2040c508e7.tar.gz')  # znedi3
sha256sums+=('2f0a453543b62386ef6050d56d12a991507d733f15aae0b5e1930ac4bcb2f0e7')
noextract+=('vsxx-11eb026af5517d69e1d3d6258d1b2c2040c508e7.tar.gz')
source+=('zsmooth-0.20.1.tar.gz::https://github.com/adworacz/zsmooth/archive/refs/tags/0.20.1.tar.gz')  # zsmooth
sha256sums+=('7049b85bcce770713034879141fdf29c89832e8c1d90d844789b8c6659197684')
noextract+=('zsmooth-0.20.1.tar.gz')
source+=('vapoursynth-zig-344caabeae1f4168b69ea6975d6ef244583e7c63.tar.gz::https://github.com/dnjulek/vapoursynth-zig/archive/344caabeae1f4168b69ea6975d6ef244583e7c63.tar.gz')  # zsmooth
sha256sums+=('385dd211a8e98d0cfd78199d5e1cb93ff442558d4fec789aef247310ca974689')
noextract+=('vapoursynth-zig-344caabeae1f4168b69ea6975d6ef244583e7c63.tar.gz')
source+=('adworacz-fftw-579b516e6b39a2a96200d248fc3c96d1ad7d9841.tar.gz::https://github.com/adworacz/fftw/archive/579b516e6b39a2a96200d248fc3c96d1ad7d9841.tar.gz')  # zsmooth
sha256sums+=('b92b046271bacec5d2015bc6fd1e5425b23479d295dc26dfa08615c1598f28b9')
noextract+=('adworacz-fftw-579b516e6b39a2a96200d248fc3c96d1ad7d9841.tar.gz')
source+=('fftw-3.3.11.tar.gz::https://www.fftw.org/fftw-3.3.11.tar.gz')  # zsmooth
sha256sums+=('5630c24cdeb33b131612f7eb4b1a9934234754f9f388ff8617458d0be6f239a1')
noextract+=('fftw-3.3.11.tar.gz')
source+=('zig-x86_64-linux-0.16.0.tar.xz::https://ziglang.org/download/0.16.0/zig-x86_64-linux-0.16.0.tar.xz')  # zsmooth
sha256sums+=('70e49664a74374b48b51e6f3fdfbf437f6395d42509050588bd49abe52ba3d00')
noextract+=('zig-x86_64-linux-0.16.0.tar.xz')
source+=('vapoursynth_dfttest2_cpu-11.2.0.tar.gz::https://files.pythonhosted.org/packages/9a/26/951dfe9ccc9d892d669f2ba28470fe34e3fe0a1a92ba58c5f06d46ed9eb0/vapoursynth_dfttest2_cpu-11.2.0.tar.gz')  # dfttest2
sha256sums+=('642f7012eb5c2595efcb0a97016495bfff965ba65cbedaecce212346e8f80927')
noextract+=('vapoursynth_dfttest2_cpu-11.2.0.tar.gz')
source+=('dfttest2-11.1.1-py3-none-any.whl::https://files.pythonhosted.org/packages/46/fb/d3f82eb02bf372890596156381c2b03bce17abe329508ad5231b34d18a8e/dfttest2-11.1.1-py3-none-any.whl')  # dfttest2
sha256sums+=('e89f40a20a32ad439e7ecee5aa314f2b3c996695c8d2482eb450524b1fb1dcf2')
noextract+=('dfttest2-11.1.1-py3-none-any.whl')
# END generated: plugin-sources

# BEGIN generated: python (packaging/sync-pkgbuild.py from uv.lock)
source+=('jetpytools-3.2.0-py3-none-any.whl::https://files.pythonhosted.org/packages/c3/13/c0241774de10eddb51c7b7c92b9c21d6af130989ffa36d7bdb63dd290f87/jetpytools-3.2.0-py3-none-any.whl')  # jetpytools 3.2.0
sha256sums+=('848594ca3eba0e8d1fd3a87ade3a05956c056172cbc0ac914e0920aa1befbe85')
noextract+=('jetpytools-3.2.0-py3-none-any.whl')
source+=('vsjetpack-2.2.7-py3-none-any.whl::https://files.pythonhosted.org/packages/4e/e7/63b370224de373056584873285b07ac1cffe2d6bb72a212255d4a2edfa81/vsjetpack-2.2.7-py3-none-any.whl')  # vsjetpack 2.2.7
sha256sums+=('2ec71bc8ddacf9daaf724c2ce3b3ae609de3785404901c1cff6df334956374f7')
noextract+=('vsjetpack-2.2.7-py3-none-any.whl')
# END generated: python

build() {
  cd "$_srcname"
  rm -rf "$srcdir"/{plugins-out,plugin-licenses,dist}   # stale output of an earlier makepkg run
  # Bundled native plugins (offline, from the pinned tarballs above); -jN from MAKEFLAGS.
  local jobs=${QTGMC6UI_JOBS:-}
  [[ -n $jobs || ! ${MAKEFLAGS:-} =~ -j[[:space:]]*([0-9]+) ]] || jobs=${BASH_REMATCH[1]}
  QTGMC6UI_JOBS=${jobs:-$(nproc)} PYTHON=/usr/bin/python3 QTGMC6UI_LICENSE_DIR="$srcdir/plugin-licenses" \
    bash packaging/plugins/build.sh "$_plugin_set" "$srcdir" "$srcdir/plugins-out"
  # The application wheel.
  python -m build --wheel --no-isolation --outdir "$srcdir/dist"
}

package() {
  cd "$_srcname"
  local root="$pkgdir/usr/lib/$pkgname" venv="$pkgdir$_venv"
  local pyver
  pyver=$(python3 -c 'import sys; print("%d.%d" % sys.version_info[:2])')

  install -d "$root/plugins"
  cp -a --no-preserve=ownership "$srcdir/plugins-out/." "$root/plugins/"

  # Offline venv on the versioned system python with system site-packages (Arch provides
  # vapoursynth/PySide6/numpy): hash-pinned wheels from source=(), then the app wheel.
  export UV_NO_CONFIG=1 UV_OFFLINE=1 UV_NO_PROGRESS=1 UV_LINK_MODE=copy \
         UV_PYTHON_DOWNLOADS=never UV_PYTHON_PREFERENCE=only-system \
         UV_CACHE_DIR="$srcdir/uv-cache"
  rm -rf "$UV_CACHE_DIR"   # a cache kept from an earlier makepkg run would serve a stale app wheel
  uv venv --python "/usr/bin/python$pyver" --system-site-packages --no-project "$venv"
  uv export --frozen --offline --no-emit-project --no-header --no-dev \
      -o "$srcdir/requirements.txt" >/dev/null
  uv pip install --python "$venv/bin/python" --no-deps --no-index --require-hashes \
      --find-links "$srcdir" --no-compile -r "$srcdir/requirements.txt"
  # Python side of the bundled plugins (plugins.json python_wheels, e.g. dfttest2).
  local whl wheels
  mapfile -t wheels < <(python3 -I packaging/plugins/manifest.py sources "$_plugin_set" | cut -f2 | grep '\.whl$' || true)
  for whl in "${wheels[@]}"; do
    uv pip install --python "$venv/bin/python" --no-deps --no-index --no-compile "$srcdir/$whl"
  done
  uv pip install --python "$venv/bin/python" --no-deps --no-index --no-compile \
      "$srcdir"/dist/qtgmc_6ui-"$pkgver"-py3-none-any.whl

  # ABI record for `qtgmc-6ui doctor` (loads every plugin once; fails the build if one is broken).
  "$venv/bin/python" -I -B packaging/write-build-info.py \
      --out "$root/build-info.json" --plugin-dir "$root/plugins" \
      --manifest packaging/plugins/manifest.py --plugin-set "$_plugin_set" \
      --site-packages "$venv/lib/python$pyver/site-packages" \
      --pkgver "$pkgver" --pkgrel "$pkgrel" --march "${QTGMC6UI_MARCH:-x86-64}"

  # Relocation + reproducibility clean-up.  venv/bin keeps only the python symlinks (entry
  # scripts carry $pkgdir shebangs; /usr/bin/qtgmc-6ui is the only entry point).
  rm -rf "$venv"/{.lock,.gitignore,CACHEDIR.TAG}
  find "$venv/bin" -mindepth 1 ! -name 'python*' -delete
  find "$venv" -name __pycache__ -prune -exec rm -rf {} +
  local d
  for d in "$venv"/lib/python*/site-packages/*.dist-info; do
    rm -f "$d"/{direct_url.json,uv_cache.json}
    sed -i -e '/^[^,]*direct_url\.json,/d' -e '/^[^,]*uv_cache\.json,/d' \
           -e '/^\.\.\/\.\.\/\.\.\/bin\//d' "$d/RECORD"
  done
  SOURCE_DATE_EPOCH=${SOURCE_DATE_EPOCH:-0} "$venv/bin/python" -I -m compileall -q -f -j1 \
      --invalidation-mode unchecked-hash -s "$pkgdir" -p / "$venv/lib"

  install -Dm755 packaging/qtgmc-6ui.launcher "$pkgdir/usr/bin/qtgmc-6ui"
  install -Dm644 packaging/qtgmc-6ui.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 src/qtgmc_6ui/gui/resources/qtgmc-6ui.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  cp -r --no-preserve=ownership "$srcdir/plugin-licenses/." "$pkgdir/usr/share/licenses/$pkgname/"
  # licence texts of sub-sources (generated _extra_licenses: tarball|member|dest)
  local entry file member dest top
  for entry in "${_extra_licenses[@]}"; do
    IFS='|' read -r file member dest <<<"$entry"
    top=$(bsdtar -tf "$srcdir/$file" | head -n1 | cut -d/ -f1)
    install -d "$(dirname "$pkgdir/usr/share/licenses/$pkgname/$dest")"
    bsdtar -xOf "$srcdir/$file" "$top/$member" >"$pkgdir/usr/share/licenses/$pkgname/$dest"
    chmod 644 "$pkgdir/usr/share/licenses/$pkgname/$dest"
  done
  local lic dist
  for lic in "$venv"/lib/python*/site-packages/*.dist-info/licenses; do
    dist=$(basename "$(dirname "$lic")"); dist=${dist%%-[0-9]*}
    [[ $dist == qtgmc_6ui ]] && continue
    ln -s "${lic#"$pkgdir"}" "$pkgdir/usr/share/licenses/$pkgname/python-$dist"
  done
}
