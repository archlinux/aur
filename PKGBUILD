# Maintainer: HanHaocheng <1849397656@qq.com>
#
# Why this is a -bin package with a private virtualenv:
#
# Upstream (volcengine/OpenViking) declares roughly 160 Python dependencies.
# Six of them are exact `==` pins that cannot coexist with the versions already
# shipped by the official repositories / AUR:
#
#     tree-sitter==0.25.2                (AUR: 0.26.0)
#     tree-sitter-language-pack==1.13.3  (AUR: 0.13.0)
#     tree-sitter-rust==0.24.0           (AUR: 0.24.2)
#     tree-sitter-php==0.24.1            (AUR: 0.24.2)
#     tree-sitter-c-sharp==0.23.1        (AUR: 0.23.5)
#     litellm>=1.83.7,<1.91.2            (AUR: 1.102.0)
#
# and five more are packaged nowhere (openviking-sdk, firecrawl-anydoc,
# json-repair, volcengine, volcengine-python-sdk).  A system-package based
# PKGBUILD is therefore impossible, so the upstream dependency set is resolved
# into a private virtualenv under /opt.  Requires network access during build().
#
# NOTE: rebuild this package after every Python minor version upgrade.
#
# Deployment scope: upstream ships no systemd unit at all — `uv tool install` +
# `openviking-server init` runs as the invoking user, reads ~/.openviking/ov.conf
# and keeps its data under that user's home.  This package follows that shape:
# binaries in /opt, no system unit, no dedicated system user.  A system daemon
# (User=openviking + StateDirectory + ProtectHome) puts the service identity and
# the config/data owner in two different homes, which makes every config change
# require root and silently ignores ~/.openviking/ov.conf.

_ovname=openviking
_prefix=/opt/$_ovname
_venv=$_prefix/venv

pkgname=openviking-bin
pkgver=0.5.10
pkgrel=1
pkgdesc="Self-evolving context database for AI agents (upstream wheel with a private virtualenv)"
arch=('x86_64' 'aarch64')
url="https://github.com/volcengine/OpenViking"
license=('AGPL-3.0-only')
depends=('glibc' 'gcc-libs' 'python')
provides=("$_ovname")
conflicts=("$_ovname" 'openviking-cli')
options=('!strip' '!debug')
install="$pkgname.install"

# Depends on $pkgver, so it must be expanded after it is set.
_wheel=$_ovname-$pkgver-cp310-abi3-manylinux_2_31_$CARCH.whl

# 无本包自带的 systemd 单元：上游默认就是「用户自己起进程 + ~/.openviking 配置」，
# 装成系统守护进程会让服务身份（openviking 用户）与数据/配置所有者（你）错位。
source=()
sha256sums=()

source_x86_64=("openviking-0.5.10-cp310-abi3-manylinux_2_31_x86_64.whl::https://files.pythonhosted.org/packages/42/34/ebd4e39f7cda7e41a1f156d6671585f9ff2b26d3d1c5dcfe03d65e5bd531/openviking-0.5.10-cp310-abi3-manylinux_2_31_x86_64.whl")
sha256sums_x86_64=('7900d6ee40eeb9a4033ec9f1f7716323fe8e95e6d43437c2f8b7731a385d8fc4')

source_aarch64=("openviking-0.5.10-cp310-abi3-manylinux_2_31_aarch64.whl::https://files.pythonhosted.org/packages/9e/f3/d11e3056d33ac963354e80769b8706968e8baefe16d88b349a943334d7a6/openviking-0.5.10-cp310-abi3-manylinux_2_31_aarch64.whl")
sha256sums_aarch64=('0bf9f83e2accb1f650c9753b4d189bcca7e291aca509c3c0b91be757596d5183')

build() {
    python -m venv --clear "$srcdir/venv"

    # Resolve the upstream dependency set into the venv.  The wheel itself is
    # checksum-verified by makepkg; its transitive dependencies come from PyPI.
    "$srcdir/venv/bin/python" -m pip install \
        --no-cache-dir \
        --disable-pip-version-check \
        --no-warn-script-location \
        --upgrade-strategy only-if-needed \
        "$srcdir/$_wheel"
}

package() {
    install -dm755 "$pkgdir$_prefix"

    cp -a "$srcdir/venv" "$pkgdir$_prefix/venv"

    # The venv was created under $srcdir, so every generated console script
    # carries a shebang (and the activate scripts a VIRTUAL_ENV) pointing into
    # the build directory.  Rewrite them to the final /opt location.
    find "$pkgdir$_venv/bin" -type f -exec sed -i "s|$srcdir/venv|$_venv|g" {} +
    sed -i "s|$srcdir/venv|$_venv|g" "$pkgdir$_venv/pyvenv.cfg"

    # CPython adds a decorative "𝜋thon" (U+1D70B, mathematical italic small pi)
    # symlink next to python when it creates a venv on a UTF-8 filesystem.  Such
    # a non-ASCII pathname cannot always be encoded by bsdtar under a C locale,
    # which makes the build depend on the ambient locale.  Nothing uses that
    # alias, so drop it and keep the package contents deterministic.
    rm -f "$pkgdir$_venv/bin/𝜋thon"

    # Entry points.  A wrapper rather than a plain symlink, so that a stale
    # venv (after a Python minor upgrade) fails with an actionable message
    # instead of a bare ModuleNotFoundError.
    local _cmd
    for _cmd in openviking openviking-server ov vikingbot; do
        cat > "$srcdir/$pkgname.$_cmd" <<'EOS'
#!/bin/sh
# openviking-bin: run @CMD@ from the private virtualenv in @VENV@.
_venv=@VENV@
_pyver=$("$_venv/bin/python" -c 'import sys; print("%d.%d" % sys.version_info[:2])' 2>/dev/null)
if [ ! -d "$_venv/lib/python$_pyver/site-packages/openviking" ]; then
	printf '%s\n' \
		"openviking: the private virtualenv in $_venv does not match the running Python ${_pyver:-?}." \
		"Rebuild openviking-bin after a Python upgrade, e.g.: paru -S openviking-bin" >&2
	exit 1
fi
exec "$_venv/bin/@CMD@" "$@"
EOS
        sed -i -e "s|@VENV@|$_venv|g" -e "s|@CMD@|$_cmd|g" "$srcdir/$pkgname.$_cmd"

        install -Dm755 "$srcdir/$pkgname.$_cmd" "$pkgdir/usr/bin/$_cmd"
    done

}
