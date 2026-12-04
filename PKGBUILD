# Maintainer: Yakov Till <yakov.till@gmail.com>
# Contributor: ⭐️NINIKA⭐️ <nikita6@bk.ru>

pkgname=revng-bin
# rev.ng publishes rolling builds only: no release tags, no version endpoint.
# The download redirect names the exact build archive (`none_<build id>.tar.xz`)
# and its publication time, and both are readable with a HEAD request, so the
# version carries them: a pacman-comparable timestamp first, the build id after.
# The source URL is derived from the build id, so one variable identifies the
# payload and a published version can never resolve to a different archive.
pkgver=0.1.1796301769.gb361ca9aa6bebf7cbdd151ed71126ddf474bf908
pkgrel=1
pkgdesc="Binary analysis framework and decompiler based on LLVM and QEMU"
arch=('x86_64')
url="https://rev.ng/"
# The framework is GPL-2.0-only. The archive also redistributes its own runtime
# and toolchain (LLVM, QEMU, glibc, gcc, python, node), and upstream documents
# each component's terms in $pkgdir/opt/revng-bin/root/share/orchestra/ with a
# per-component file list; those texts are mirrored to /usr/share/licenses.
license=('GPL-2.0-only')
depends=('bash' 'glibc')
makedepends=('patchelf')
provides=('revng')
conflicts=('revng')
# The archive is the pristine upstream build: keep its bytes identical to the
# checksum manifest upstream ships inside it, keep the debug symbols some of its
# files still carry, and keep the static libraries its toolchain links against.
options=('!strip' '!debug' 'staticlibs')

latestver() {
    local url='https://rev.ng/downloads/revng-distributable/master.tar.xz'
    local headers location published rev
    headers=$(curl --fail --silent --show-error --head --location \
        --max-time 120 "$url") || return 1
    location=$(printf '%s\n' "$headers" | tr -d '\r' |
        sed -n 's/^[Ll]ocation: *//p' | tail -n 1)
    published=$(printf '%s\n' "$headers" | tr -d '\r' |
        sed -n 's/^[Ll]ast-[Mm]odified: *//p' | tail -n 1)
    [[ $location == */none_*.tar.xz && -n $published ]] || return 1
    rev=${location##*/none_}
    rev=${rev%.tar.xz}
    printf '0.1.%s.g%s\n' "$(LC_ALL=C date -u --date="$published" +%s)" "$rev"
}

source=("revng-${pkgver}.tar.xz::https://rev.ng/downloads/revng-distributable/none_${pkgver##*.g}.tar.xz")
sha256sums=('325e7c701d51a513ac613c73e8fb5fe8552cb6788b40189fc4e080f5e31b1123')

prepare() {
    local tree="${srcdir}/revng-public-demo"
    [[ -d $tree ]] || { printf 'error: %s missing, the archive layout changed\n' "$tree" >&2; exit 1; }

    # Upstream ships a manifest of every file it built. Verifying it here proves
    # the download is the published payload, complete and unsubstituted; once the
    # repairs below touch the tree, nothing can establish that any more.
    ( cd "$tree" && sha256sum --quiet --check checksums.sha256 ) || exit 1

    # Links that point at files upstream pruned from the archive (its node
    # package-manager tree and the terminfo database). A package may not ship a
    # link into nothing, and these are inert: nothing in the tree follows them.
    local link target
    while IFS= read -r -d '' link; do
        target=$(readlink --canonicalize-missing -- "$link")
        case $target in
            "${tree}"/*) [[ -e $target ]] || rm -f -- "$link" ;;
        esac
    done < <(find "$tree" -type l -print0)

    # Everything else in the tree resolves inside the prefix by construction. Four
    # files kept the build tree's absolute paths, and one of them also starts its
    # DT_RUNPATH with an empty element, which makes the loader search the current
    # directory for a library; rewriting them keeps every lookup in the prefix.
    local f rpath
    for f in root/lib64/libyaml.so \
        root/lib64/llvm/clang-release/lib/x86_64-unknown-linux-gnu/libc++.so.1.0 \
        root/lib64/python3.14/site-packages/revng/internal/_pipebox.so; do
        rpath=$(patchelf --print-rpath "${tree}/${f}" | tr ':' '\n' |
            awk 'NF && $0 !~ /\/builds\/gitlab\/revng\/orchestra\//' | paste -sd :)
        [[ -n $rpath ]] || rpath='$ORIGIN'
        patchelf --set-rpath "$rpath" "${tree}/${f}" || exit 1
    done
    patchelf --set-rpath '$ORIGIN/../lib' "${tree}/root/link-only/libexec/pt_chown" || exit 1

    # Upstream's updater would replace this tree with a newer tarball behind the
    # package manager's back; refuse, naming the way updates actually arrive.
    printf '%s\n' \
        '#!/usr/bin/env python3' \
        'import sys' \
        'sys.exit("revng-bin is managed by pacman: update it with `pacman -Syu` instead of rebuilding it in place.")' \
        > "${tree}/root/libexec/revng/update"
    chmod 755 "${tree}/root/libexec/revng/update"

    # The shipped manifest has to keep describing the shipped tree.
    local -a repaired=(
        root/lib64/libyaml.so
        root/lib64/llvm/clang-release/lib/x86_64-unknown-linux-gnu/libc++.so.1.0
        root/lib64/python3.14/site-packages/revng/internal/_pipebox.so
        root/link-only/libexec/pt_chown
        root/libexec/revng/update
    )
    local result
    for f in "${repaired[@]}"; do
        result=$(sha256sum -- "${tree}/${f}")
        sed -i "s|^[0-9a-f]*  ${f}\$|${result%% *}  ${f}|" "${tree}/checksums.sha256" || exit 1
    done

    # A .pyc is reused only when it still matches its source, and makepkg rewrites
    # every packaged mtime after package() returns, so upstream's bytecode went
    # stale the moment the package was installed: each run recompiled the same
    # modules in memory and, in a root-owned prefix, could never cache the result.
    # Recompiling with hash-based invalidation makes the bytecode independent of
    # mtimes, and the -O/-OO variants go because nothing in the tree runs the
    # interpreter with them.
    find "${tree}/root" -name '*.opt-*.pyc' -delete || exit 1
    "${tree}/root/bin/python3.14" -E -m compileall -q -f -j 0 \
        --invalidation-mode checked-hash \
        -s "${tree}" -p /opt/revng-bin \
        "${tree}/root/lib64/python3.14" "${tree}/root/bin" || exit 1
    find "${tree}/root/lib64/python3.14" "${tree}/root/bin" \
        -exec touch -h -d "@${SOURCE_DATE_EPOCH}" {} + || exit 1

    # Bytecode is listed in the manifest, so it is recomputed rather than
    # patched line by line; every other entry stays byte-for-byte as shipped.
    awk '!/\.pyc$/' "${tree}/checksums.sha256" > "${srcdir}/checksums.new" || exit 1
    ( cd "${tree}" && find root -name '*.pyc' -print0 | sort -z |
        xargs -0 sha256sum ) >> "${srcdir}/checksums.new" || exit 1
    mv "${srcdir}/checksums.new" "${tree}/checksums.sha256" || exit 1
}

check() {
    local tree="${srcdir}/revng-public-demo"
    local dangling

    dangling=$(find "$tree" -type l -print0 |
        while IFS= read -r -d '' link; do [[ -e $link ]] || printf '%s\n' "$link"; done)
    [[ -z $dangling ]] || { printf 'dangling links: %s\n' "$dangling" >&2; exit 1; }

    # The build must be the revision its own component manifest names, so a
    # mismatched archive cannot pass as the version the PKGBUILD claims.
    local rev
    rev=$(sed -n 's|.*linux-x86-64/revng/optimized/\([0-9a-f]\{40\}\)_.*|\1|p' \
        "$tree/root/share/orchestra/revng.json")
    [[ -n $rev ]] \
        || { printf 'error: %s names no revision\n' "$tree/root/share/orchestra/revng.json" >&2; exit 1; }
    local reported
    reported=$("$tree/revng" --version) \
        || { printf 'error: %s --version failed\n' "$tree/revng" >&2; exit 1; }
    [[ $reported == *"${rev:0:7}"* ]] \
        || { printf 'error: the tree reports "%s", its manifest names %s\n' \
                "$reported" "$rev" >&2; exit 1; }

    # End-to-end: decompile the static binary upstream ships for its own tests.
    # This is the only check that exercises the pipeline, and it runs on the
    # extracted archive, keeping all state on the build filesystem rather than in
    # whatever /tmp happens to be. The C goes to a file instead of into grep:
    # grep -q exits at its first match, leaving revng writing megabytes into a
    # closed pipe, and that write error fails the gate intermittently and
    # invisibly. A failed run keeps $work for inspection; a passing one removes it.
    local work="${srcdir}/check-work"
    rm -rf "$work" && mkdir -p "$work" || exit 1
    cp "$tree/root/share/revng/calc-x86-64-static" "${work}/calc" || exit 1
    ( cd "$work" || exit 1
      export XDG_CACHE_HOME="${work}/cache"
      "$tree/revng" project init ./calc >/dev/null || exit 1
      "$tree/revng" project artifact emit-c > "${work}/calc.c" ) \
        || { printf 'error: revng did not decompile %s\n' "${work}/calc" >&2; exit 1; }
    grep -q 'c\.function' "${work}/calc.c" \
        || { printf 'error: %s carries no C function scope\n' "${work}/calc.c" >&2; exit 1; }
    rm -rf "$work"

    # Nothing may record the build path: makepkg only warns about it, and a
    # traceback or a resource lookup pointing at a directory no user has is a
    # defect that survives every other check.
    local leaked
    leaked=$(grep -rlF --binary-files=text -- "${srcdir}" "$tree" | head -5)
    [[ -z $leaked ]] \
        || { printf 'build path embedded in: %s\n' "$leaked" >&2; exit 1; }

    # Every shipped .pyc must still match its source: a stale one makes each run
    # recompile the module in memory, and a root-owned prefix cannot cache it.
    # This applies the interpreter's own validation rule, per header mode.
    "$tree/root/bin/python3.14" -E - "$tree" <<'PY' || exit 1
import importlib.util, pathlib, struct, sys

root = pathlib.Path(sys.argv[1])
stale = []
for pyc in root.rglob("*.pyc"):
    header = pyc.read_bytes()[:16]
    source = pyc.parent.parent / (pyc.name.split(".")[0] + ".py")
    if not source.is_file():
        continue
    if struct.unpack_from("<I", header, 4)[0] & 1:
        current = importlib.util.source_hash(source.read_bytes()) == header[8:16]
    else:
        recorded = struct.unpack_from("<II", header, 8)
        stat = source.stat()
        current = (int(stat.st_mtime), stat.st_size) == recorded
    if not current:
        stale.append(str(source.relative_to(root)))
if stale:
    print("stale bytecode for %d module(s), e.g. %s"
          % (len(stale), ", ".join(stale[:5])), file=sys.stderr)
    sys.exit(1)
PY
}

package() {
    local tree="${srcdir}/revng-public-demo"
    local dest="${pkgdir}/opt/revng-bin"

    # The whole tree is one self-contained prefix: its binaries carry
    # $ORIGIN-relative RUNPATHs and resolve every resource from their own path,
    # so it ships as a unit and stays relocatable.
    install -d "$dest"
    cp -a --no-preserve=ownership "${tree}/." "$dest/"

    # The launcher derives its prefix from its own path, so it has to be run
    # through that path; a symlink into /usr/bin would resolve to /usr/bin.
    install -d "${pkgdir}/usr/bin"
    printf '%s\n' \
        '#!/bin/sh' \
        'exec /opt/revng-bin/revng "$@"' \
        > "${pkgdir}/usr/bin/revng"
    chmod 755 "${pkgdir}/usr/bin/revng"

    install -d "${pkgdir}/usr/share/licenses/${pkgname}"
    install -m644 "${dest}/root/share/orchestra/"*.license \
        "${pkgdir}/usr/share/licenses/${pkgname}/"
}
