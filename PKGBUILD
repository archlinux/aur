pkgname=python-pymobiledevice3-git
pkgver=11.83.2.r0.g9a42d13
pkgrel=2
pkgdesc='Pure python3 implementation for working with iDevices (iPhone, etc...) (git version)'
arch=('x86_64')
url='https://github.com/doronz88/pymobiledevice3'
license=('GPL-3.0-or-later' 'MIT' 'BSD-3-Clause' '0BSD' 'LGPL-3.0-only')
depends=(python glibc libgcc ipython python-bpylist2 python-pygments python-daemonize
         python-rich python-ansilogs python-requests python-packaging python-typing_extensions
         python-pygnuutils python-cryptography python-fastapi uvicorn python-wsproto
         python-pillow python-questionary python-ifaddr python-hyperframe python-psutil
         python-pytun-pmd3 python-prompt_toolkit python-python-pcapng python-pyiosbackup
         python-typer python-typer-injector python-defusedxml "python-bytestruct>=0.2.0" python-av
         asgi-webdav python-arrow python-click python-lzfse python-pycryptodome
         python-remotezip2 python-termcolor)
makedepends=(git python-build python-installer python-setuptools-scm python-wheel
             python-hatchling python-uv-dynamic-versioning maturin cargo clang cmake)
optdepends=('usbmuxd: connect to paired devices over USB'
            'libusb: access USB devices directly'
            'lldb: debug apps on a device'
            'gvfs: mount device files through WebDAV'
            'xdg-utils: open mounted files in the desktop file manager')
provides=("python-pymobiledevice3=${pkgver}")
conflicts=('python-pymobiledevice3')
# GCC LTO objects leave unresolved AWS-LC symbols in the Rust extension.
options=('!lto' '!debug')

# The AUR PyTCP package does not contain the pmd fork. PyIMG4 needs asn1 2.x,
# and the tunnel implementation needs qh3 1.x. Build these and the missing
# or outdated libraries from source under pymobiledevice3._vendor.
_pypi=https://files.pythonhosted.org/packages/source
source=(
  "git+${url}.git#branch=master"
  "$_pypi/a/apple-symbols/apple_symbols-0.0.7.tar.gz"
  "$_pypi/a/asn1/asn1-2.8.0.tar.gz"
  "$_pypi/d/developer-disk-image/developer_disk_image-0.4.0.tar.gz"
  "$_pypi/i/ipsw-parser/ipsw_parser-1.14.0.tar.gz"
  "$_pypi/o/opack2/opack2-0.2.0.tar.gz"
  "$_pypi/p/pmd-net-addr/pmd_net_addr-0.0.3.tar.gz"
  "$_pypi/p/pmd-net-proto/pmd_net_proto-0.0.3.tar.gz"
  "$_pypi/p/pmd-pytcp/pmd_pytcp-0.3.9.tar.gz"
  "$_pypi/p/pycrashreport/pycrashreport-2.14.0.tar.gz"
  "$_pypi/p/pyimg4/pyimg4-0.8.9.tar.gz"
  "$_pypi/p/pykdebugparser/pykdebugparser-1.10.2.tar.gz"
  "$_pypi/p/pylzss/pylzss-0.3.9.tar.gz"
  "$_pypi/q/qh3/qh3-1.9.4.tar.gz"
  "$_pypi/s/symbolicator-server/symbolicator_server-0.7.0.tar.gz"
  'https://github.com/whitequark/python-itanium_demangler/archive/refs/tags/v1.1.tar.gz'
)
sha256sums=('SKIP'
            'd9f42286f9fc2a2868fc10b41feb24ce81f4e5915b46a7ad0a2702c3f06c99b5'
            'adf77ddc2707cf420c0eae3b99ee30e913afcf0936467d42669820ce6b7d150a'
            '7f6b7b757dc0137c6e424854b0163ac3a2b27cdddc312d097d827ede77230314'
            '821a789a4fb6f70c4e826c0978269f1f265e11b181eb08306e9630c245308c07'
            '997ab3fe4540610f10c8072a34fa69246c229b5e2bbf3f383cbe6f2884cbf1a4'
            '1b0fcb3b77f30076237360eb4cf0243483278a2650fd4a194985cc69b1de07e5'
            'e23d7d68cd13399ff2bf0613f9756e221ead6fd54010cf85186c2ab650631cd7'
            '6429509ac8ba45ba17dee12e14c3d06d7bbadd5c12f0d6d4a961bf4bafe19ca5'
            '9516cd6c9ced5363e8d7ce78bc18840c468525f897a71eee22951c9f36b302af'
            'dd2d2a00573bdce3120d5d2a10a645727a1147930e45e67e40c79ad6061ce0dd'
            'cac410953a8b56c9fe04703f1cc9c64da75291102d14be03112b21930e7ec516'
            '4a8c9922deceab516c4139627690dbffa59aa7b336c9a7364a8c48154790e86b'
            'bd2ea9baf19656c544a48a56a195f2ac257cd973b566f5f2998fa3b7446281a1'
            'e4c684af41a83e23f3abb478bd8ade440085b26d87d30754417be46d75ea8b5d'
            'b919af8c229247824ad8e0f8f670855b23d9b816560befb122d70ee59b062e89')

pkgver() {
  cd pymobiledevice3
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

prepare() {
  cd qh3-*/
  cargo fetch --locked
  sed -i '/\[tool.maturin.sbom\]/,/^\[/s/^rust = true/rust = false/' pyproject.toml
  # Use the x86_64 Linux bindings supplied by aws-lc-sys.
  sed -i 's/features=\["bindgen"\], //' Cargo.toml
  cargo metadata --offline --format-version 1 >/dev/null
}

build() {
  local project site modules
  rm -rf dist vendor stage pymobiledevice3/{build,dist}
  for project in *-*/; do
    if [[ $project == qh3-* ]]; then
      maturin build --manifest-path "$project/Cargo.toml" --release --frozen --out "$srcdir/dist"
    else
      python -m build --wheel --no-isolation --outdir "$srcdir/dist" "$project"
    fi
  done
  python -m installer --no-compile-bytecode --destdir=vendor dist/*.whl
  python -m build --wheel --no-isolation pymobiledevice3
  python -m installer --no-compile-bytecode --destdir=stage pymobiledevice3/dist/*.whl
  site="stage$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
  rm -rf "$site"/{build,misc,overrides}
  rm -rf vendor/usr/lib/python*/site-packages/{build,gifs,include,overrides}
  mv vendor/usr/lib/python*/site-packages "$site/pymobiledevice3/_vendor"

  # Qualify private imports without changing sys.path for other Python programs.
  modules=$(find "$site/pymobiledevice3/_vendor" -mindepth 1 -maxdepth 1 \
    ! -name '*.dist-info' -printf '%f\n' | cut -d. -f1 | sort -u | paste -sd '|')
  find "$site/pymobiledevice3" -name '*.py' -exec sed -Ei \
    -e "s/^([[:space:]]*)from ($modules)\\b/\\1from pymobiledevice3._vendor.\\2/" \
    -e "s/^([[:space:]]*)import ($modules)\\./\\1import pymobiledevice3._vendor.\\2./" \
    -e "s/^([[:space:]]*)import ($modules)\\b/\\1from pymobiledevice3._vendor import \\2/" {} +
  sed -i "s/version(__package__)/'$(sed -n 's/^Version: //p' pyimg4-*/PKG-INFO)'/" \
    "$site/pymobiledevice3/_vendor/pyimg4/__init__.py"

  # Check upstream constraints before removing requirements satisfied privately.
  python - "$site" <<'PY'
import sys
from importlib.metadata import distributions
from pathlib import Path
from packaging.requirements import Requirement
from packaging.utils import canonicalize_name

site = Path(sys.argv[1])
private = {canonicalize_name(d.name): d.version
           for d in distributions(path=[str(site / "pymobiledevice3/_vendor")])}
metadata = next(site.glob("pymobiledevice3-*.dist-info/METADATA"))
lines = metadata.read_text().splitlines(keepends=True)
for index, line in enumerate(lines):
    if not line.strip():
        break
    if line.startswith("Requires-Dist: "):
        req = Requirement(line.removeprefix("Requires-Dist: ").strip())
        version = private.get(canonicalize_name(req.name))
        if version and (not req.marker or req.marker.evaluate()):
            if version not in req.specifier:
                sys.exit(f"Update the bundled source for {req.name}. Found {version}, need {req}.")
            lines[index] = ""
metadata.write_text("".join(lines))
PY
}

check() {
  local site
  site=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
  export PYTHONPATH="$srcdir/stage$site"
  export PYTHONDONTWRITEBYTECODE=1
  stage/usr/bin/pymobiledevice3 --help >/dev/null
  stage/usr/bin/pymobiledevice3 remote --help >/dev/null
  stage/usr/bin/pymobiledevice3 restore --help >/dev/null
  python -c '
from importlib import import_module
from pymobiledevice3.__main__ import CLI_GROUPS
from pymobiledevice3.remote import tunnel_service, userspace_tunnel
from pymobiledevice3._vendor.pyimg4 import IM4P

for module in CLI_GROUPS.values():
    import_module(f"pymobiledevice3.cli.{module}")

image = IM4P(fourcc="krnl", description="test", payload=b"payload")
assert IM4P(image.output()).fourcc == "krnl"
'
}

package() {
  cp -a stage/usr "$pkgdir/"
}
