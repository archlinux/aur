# Maintainer: Peter Jung ptr1337 <admin@ptr1337.dev>
# Maintainer: Piotr Gorski <piotrgorski@cachyos.org>
# Maintainer: Vasiliy Stelmachenok <ventureo@cachyos.org>
# Contributor: Jan Alexander Steffens (heftig) <jan.steffens@gmail.com>
# Contributor: Tobias Powalowski <tpowa@archlinux.org>
# Contributor: Thomas Baechler <thomas@archlinux.org>

# This fork retargets the CachyOS kernel at Yocto/OpenEmbedded development on a
# desktop workstation. It is still a desktop - the machine is interactive, which
# is why _preempt stays full - but it spends its hours compiling on every core,
# and three upstream defaults are tuned for gaming rather than for that: a
# 1000Hz tick that every busy thread pays, full tickless (which only earns
# anything for CPUs isolated with nohz_full=, and which upstream itself warns
# costs consistency), and cubic over BBR when much of the work is fetching
# sources from distant mirrors. See _HZ_ticks, _tickrate and _tcp_bbr3 below for
# the reasoning on each.
#
# It also runs the mainline EEVDF scheduler; see _cpusched. pkgrel follows CachyOS's
# numbering for a patch-only rebuild - see the note there.
#
# It also carries one local patch, kbuild-speedup.patch: a backport to 7.3 of the Linux
# 7.4 build-speed work (kallsyms, mksysmap, Kconfig probe caching, modpost, objtool and
# batched module finalisation). It touches the build scripts and objtool, and how module
# metadata and symbol tables are emitted (include/linux/module.h, vermagic.h,
# vmlinux.lds.h), not scheduler or driver code. The header of the patch lists its 33
# commits and where each comes from. It is added for the 7.3 series only.

### BUILD OPTIONS
# Set these variables to ANYTHING that is not null or choose proper variable to enable them

### Compiler launcher
# auto picks sccache when its binary is on PATH, otherwise ccache; "sccache" or
# "ccache" forces one. The two never wrap the same compile because sccache keeps
# its own cache.
: "${_cc_launcher:=auto}"
: "${_make_jobs:=}"   # make -j value; empty means automatic (nproc plus distributed cpus)

### Selecting CachyOS config
: "${_cachy_config:=yes}"

### Selecting the CPU scheduler
# ATTENTION - only one of the following values can be selected:
# 'bore' - select 'Burst-Oriented Response Enhancer'
# 'bmq' - select 'BMQ Scheduler'
# 'hardened' - select 'BORE Scheduler hardened' ## kernel with hardened config and hardening patches with the bore scheduler
# 'cachyos' - select 'CachyOS Default Scheduler (EEVDF)'
# 'eevdf' - select 'EEVDF Scheduler'
# 'rt' - select EEVDF, but includes a series of realtime patches
# 'rt-bore' - select Burst-Oriented Response Enhancer, but includes a series of realtime patches
# Build machine: eevdf, the mainline scheduler, with no scheduler patch to carry.
# BORE was the default, but its CachyOS patch lags the stable tags: against 7.3.1 it
# left an unguarded sysctl_sched_base_slice use at fair.c:1175 and prepare() built a
# kernel that did not compile. sched_ext is enabled (SCHED_CLASS_EXT=y), so scx_lavd
# or scx_bpfland from the scx-scheds package can replace EEVDF at runtime without a
# rebuild. _cpusched=bore still works: its patch and checksum are added only then.
: "${_cpusched:=eevdf}"

### Tweak kernel options prior to a build via nconfig
: "${_makenconfig:=no}"

### Tweak kernel options prior to a build via xconfig
: "${_makexconfig:=no}"

# Compile ONLY used modules to VASTLYreduce the number of modules built
# and the build time.
#
# To keep track of which modules are needed for your specific system/hardware,
# give module_db script a try: https://aur.archlinux.org/packages/modprobed-db
# This PKGBUILD read the database kept if it exists
#
# More at this wiki page ---> https://wiki.archlinux.org/index.php/Modprobed-db
#
# On by default: the module set is the one tracked next to this file in
# modules.pc1 (this workstation's loaded and hardware-resolved modules), plus
# modules.always, the crash-capture and debugging modules that are only loaded
# after something goes wrong and so never show up in an lsmod snapshot (ramoops,
# netconsole, EDAC). Set to "no" to build every module, which a machine with
# different hardware needs.
: "${_localmodcfg:=yes}"

# Path to the list of used modules. Empty uses the tracked modules.pc1; point it
# at a modprobed-db database to use that instead. modules.always is appended
# either way.
: "${_localmodcfg_path:=}"

# Build BTF for every module (CONFIG_DEBUG_INFO_BTF_MODULES). "no" skips one pahole
# run per module, so BPF programs cannot use BTF for module types or kfuncs.
# vmlinux keeps its own BTF, which is what tracing and CO-RE programs read.
# yes - keep the config's setting
# no  - turn it off
: "${_btf_modules:=no}"

# Use the current kernel's .config file
# Enabling this option will use the .config of the RUNNING kernel rather than
# the ARCH defaults. Useful when the package gets updated and you already went
# through the trouble of customizing your config options.  NOT recommended when
# a new kernel is released, but again, convenient for package bumps.
: "${_use_current:=no}"

### Enable KBUILD_CFLAGS -O3
: "${_cc_harder:=yes}"

### Set performance governor as default
: "${_per_gov:=no}"

### Enable TCP_CONG_BBR3
# Build machine: source fetches from the Yocto mirrors are long-haul, where BBR
# beats cubic. This also switches the default qdisc from fq_codel to fq, which
# is the pairing BBR's pacing was designed around.
: "${_tcp_bbr3:=yes}"

### Running with a 1000HZ, 750Hz, 600 Hz, 500Hz, 300Hz, 250Hz and 100Hz tick rate
# Build machine: 1000Hz is a desktop-latency choice, and every one of the 32
# threads takes that tick while a build saturates them. 300 cuts the timer
# interrupt load without giving up enough granularity to matter here.
: "${_HZ_ticks:=300}"

## Choose between periodic, idle or full
### Full tickless can give higher performances in various cases but, depending on hardware, lower consistency.
# Build machine: full tickless only pays off for CPUs isolated with nohz_full=,
# which this box does not set - a build wants every core, not a quiet one. That
# left the complexity with none of the benefit, and upstream's own warning about
# lower consistency is the wrong trade for a machine that builds for hours.
: "${_tickrate:=idle}"

## Choose between full, lazy or dynamic
# Full: Makes all non-critical kernel code preemptible to reduce latency
# Lazy: Same as full but instead of preempting immediately it waits for signals from the scheduler
#       in an attempt to boost throughput.
#       In practice, this doesn't seem to perform well as both throughput and latency suffer
#       compared to full.
: "${_preempt:=full}"

### Transparent Hugepages
# ATTENTION - one of two predefined values should be selected!
# 'always' - always enable THP
# 'madvise' - madvise, prevent applications from allocating more memory resources than necessary
# More infos here:
# https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/7/html/performance_tuning_guide/sect-red_hat_enterprise_linux-performance_tuning_guide-configuring_transparent_huge_pages
: "${_hugepage:=always}"

# CPU compiler optimizations - Detected when left empty
# - "" (detect the AMD CPU doing the build, e.g. znver5, and compile for it)
# - "native" (use compiler autodetection, evaluated on whichever host compiles)
# - "zen4" (Use znver4 compiler optimizations)
# - "generic_v1" to "generic_v4" (x86-64 levels, to share the package between machines with different CPU µarch)
#
# Left empty on purpose: the build host's CPU is read from /proc/cpuinfo and the
# compiler, and passed as an explicit -march, so a distributed build compiles for the
# machine that will run the kernel and not for the helper that happens to compile it.
# The build refuses a non-AMD host. Only Zen 4 and newer are detected, since the
# source has no option to carry older ones; those fall back to x86-64-v3. The package
# is therefore tied to the CPU that built it. INVARIANT: do not ship a built package
# between machines with different CPUs. If that ever changes, set "zen4", which the
# whole fleet runs natively.
: "${_processor_opt:=}"

# Clang LTO mode, only available with the "llvm" compiler - options are "none", "full" or "thin".
# ATTENTION - one of three predefined values should be selected!
# "full: uses 1 thread for Linking, slow and uses more memory, theoretically with the highest performance gains."
# "thin: uses multiple threads, faster and uses less memory, may have a lower runtime performance than Full."
# "thin-dist: Similar to thin, but uses a distributed model rather than in-process: https://discourse.llvm.org/t/rfc-distributed-thinlto-build-for-kernel/85934"
# "none: disable LTO
: "${_use_llvm_lto:=thin-dist}"

# Use suffix -lto only when requested by the user
# yes - enable -lto suffix
# no - disable -lto suffix
# https://github.com/CachyOS/linux-cachyos/issues/36
: "${_use_lto_suffix:=no}"

# Use suffix -gcc when requested by the user
# Enabled by default to show the difference between LTO kernels and GCC kernels
: "${_use_gcc_suffix:=yes}"

# KCFI is a proposed forward-edge control-flow integrity scheme for
# Clang, which is more suitable for kernel use than the existing CFI
# scheme used by CONFIG_CFI_CLANG. kCFI doesn't require LTO, doesn't
# alter function references to point to a jump table, and won't break
# function address equality.
: "${_use_kcfi:=no}"

# Build the zfs module in to the kernel
# WARNING: The ZFS module doesn't build with selected RT sched due to licensing issues.
# If you use ZFS, refrain from building the RT kernel
: "${_build_zfs:=no}"

# Builds the open nvidia module and package it into a own base
# This does replace the requirement of nvidia-open-dkms
# Use this only if you have Turing+ GPU
: "${_build_nvidia_open:=no}"

# Builds the r8125 module and package it into its own package
# Replaces requirement for r8125-dkms
: "${_build_r8125:=no}"

# Build a debug package with non-stripped vmlinux.
# Defaults to YES here (upstream defaults to no): the whole point of this fork is
# post-mortem work, and crash(8) refuses a vmcore with "no debugging data
# available" unless it has a DWARF vmlinux. The stock kernel ships .symtab only,
# which is enough for makedumpfile -x but NOT for crash. The -dbg package puts a
# full-DWARF vmlinux at /usr/src/debug/${pkgbase}/vmlinux.
: "${_build_debug:=yes}"

# Enable AUTOFDO_CLANG for the first compilation to create a kernel, which can be used for profiling
# Workflow:
# https://cachyos.org/blog/2411-kernel-autofdo/
# 1. Compile Kernel with _autofdo=yes and _build_debug=yes
# 2. Boot the kernel in QEMU or on your system, see Workload
# 3. Profile the kernel and convert the profile, see Generating the Profile for AutoFDO
# 4. Put the profile into the sourcedir
# 5. Run kernel build again with the _autofdo_profile_name path to profile specified
: "${_autofdo:=no}"

# Name for the AutoFDO profile
: "${_autofdo_profile_name:=}"

# Propeller should be applied, after the kernel is optimized with AutoFDO
# Workflow:
# 1. Proceed with above AutoFDO Optimization, but enable at the final compilation also _propeller
# 2. Boot into the AutoFDO Kernel and profile it
# 3. Convert the profile into the propeller profile, example:
# create_llvm_prof --binary=/usr/src/debug/linux-cachyos-rc/vmlinux --profile=propeller.data --format=propeller --propeller_output_module_name --out=propeller_cc_profile.txt --propeller_symorder=propeller_ld_profile.txt
# 4. Place the propeller_cc_profile.txt and propeller_ld_profile.txt into the srcdir
# 5. Enable _propeller_prefix
: "${_propeller:=no}"

# Enable this after the profiles have been generated
: "${_propeller_profiles:=no}"

# ATTENTION: Do not modify after this line
_is_lto_kernel() {
    [[ "$_use_llvm_lto" = "thin" || "$_use_llvm_lto" = "full"  || "$_use_llvm_lto" = "thin-dist" ]]
    return $?
}

_is_ci_build() {
    [[ -n "$CI" || -n "$GITHUB_RUN_ID" ]]
    return $?
}

# Local override for the package-name suffix, so a personally-patched kernel can
# live alongside the distro one permanently.
#
# Required, not cosmetic: the repo's linux-cachyos declares
# `Replaces: linux-cachyos-lto` (upstream folded the LTO variant into the main
# package), so a locally built kernel using that name is REMOVED and replaced by
# stock on the next -Syu - even while it is the running kernel. Any suffix
# outside CachyOS's flavor namespace (cachyos, -bmq, -bore, -cacule, -deckify,
# -eevdf, -hardened, -lts, -lto, -rc, -rt-bore, -server) is immune, because a
# Replaces/Provides rule can only name a package that exists upstream.
#
# Also makes uname -r self-identifying, so crash dumps, /var/crash/<ts>/uname.txt
# and GRUB entries all name the patched kernel outright rather than masquerading
# as a distro flavor.
#
# This package DEFAULTS to the personal suffix (it is a dedicated fork of the
# upstream PKGBUILD, not the upstream package), so a plain `makepkg -s` produces
# linux-cachyos-jetm. Override the default to build some other name.
#   _pkgsuffix_override=cachyos-other makepkg -s
: "${_pkgsuffix_override:=cachyos-jetm}"

if [ -n "$_pkgsuffix_override" ]; then
    _pkgsuffix="$_pkgsuffix_override"
elif _is_lto_kernel && [ "$_use_lto_suffix" = "yes"  ]; then
    _pkgsuffix=cachyos-lto
elif ! _is_lto_kernel && [ "$_use_gcc_suffix" = "yes" ]; then
    _pkgsuffix=cachyos-gcc
else
    _pkgsuffix=cachyos
fi

pkgbase="linux-$_pkgsuffix"
_major=7.3
_minor=10
#_minorc=$((_minor+1))
#_rcver=rc8
pkgver=${_major}.${_minor}
_tagrel=1
# Pinned to match the distro package's pkgrel (linux-cachyos 7.1.5-1) rather
# than tracking upstream's PKGBUILD pkgrel. This fork exists to be compared
# against the stock kernel, so the version string should differ ONLY by the
# -cachyos-jetm suffix: `uname -r` reads 7.1.5-1-cachyos-jetm vs stock's
# 7.1.5-1-cachyos, which makes /var/crash/<ts>/uname.txt unambiguous about which
# base a dump came from. Re-pin whenever the distro package's pkgrel moves.
#
# HAZARD, and a pkgrel bump does not remove it: installing ANY new build of this
# kernel replaces or deletes the running kernel's own /usr/lib/modules/$(uname -r)
# tree, so a module that is not already loaded fails to load until the reboot.
# Both forms have been seen:
#   - Equal pkgrel: the install REINSTALLS over the tree. The kernel in memory is
#     the old build while the modules on disk are the new one, which showed up as
#     a graphical login that would not start while root on a TTY still worked.
#   - Higher pkgrel: pacman removes the old version's files, tree included.
#     Measured 2026-11-06: upgrading 7.3.1-1 -> 7.3.1-2 under a running 7.3.1-1
#     deleted /usr/lib/modules/7.3.1-1-cachyos-jetm, and mounting an exfat stick
#     then failed with "Filesystem type exfat not configured in kernel".
# Reboot straight after installing. Or install kernel-modules-hook (optdepends):
# its pacman hooks copy the running kernel's tree aside before the transaction and
# put it back after, and they trigger on usr/lib/modules/*/vmlinuz, which this
# package ships, so the -cachyos-jetm suffix does not matter. That is from reading
# its hook files; it has not been exercised on this package yet.
#
# pkgrel is set by update-version.sh to _tagrel plus the number of commits
# CachyOS has made since that tag to the kernel-patches files this package
# fetches, which matches how CachyOS numbered a patch-only rebuild (linux-cachyos
# 7.3.0-2 -> 7.3.0-3). It is also kept at least one above the previous build at
# the same kernel version, so every build has its own `uname -r` and installs as a
# visible upgrade. That is all it does: it does not protect the running kernel's
# module tree, see the HAZARD above.
pkgrel=1
_srcname=cachyos-${_major}.${_minor}-${_tagrel}
# Kept short: the split packages append their own suffixes to this string
# ("... kernel and modules", "Non-stripped vmlinux file for the ..."), so a long
# description reads badly in pacman output. The full rationale is in the header.
pkgdesc='CachyOS kernel tuned for Yocto/OE development on a desktop workstation rather than gaming'
_kernver="$pkgver-$pkgrel"
_kernuname="${pkgver}-${_pkgsuffix}"
arch=('x86_64')
url="https://github.com/CachyOS/linux-cachyos"
license=('GPL-2.0-only')
options=('!strip' '!debug' '!lto')
makedepends=(
  bc
  binutils
  cpio
  gettext
  glibc
  libelf
  libgcc
  openssl
  pahole
  perl
  python
  rust
  rust-bindgen
  rust-src
  tar
  xxhash
  xz
  zlib
  zstd
)

# makepkg reuses any file already in the package directory ("Found ...") and
# never re-downloads it, so a patch left by an earlier build was reused after
# CachyOS changed it: updpkgsums then pinned the old b2sum and validation passed
# on the wrong file. It failed loudly on a series bump (prepare() rejected
# hunks) and silently when BORE changed inside 7.3 (the b2sum was re-pinned to
# the old patch). _purge_fetched_patches, below the source arrays, deletes every patch
# fetched from kernel-patches whenever this file is sourced, so each run
# downloads them fresh. The dkms-clang and scheduler patches are also saved as
# <name>-${_major}.patch (the name::url form) to keep the series in the file name.
_patchsource="https://raw.githubusercontent.com/cachyos/kernel-patches/master/${_major}"
_nv_ver=620.85.02
_nv_pkg="NVIDIA-Linux-x86_64-${_nv_ver}"
_nv_open_pkg="NVIDIA-kernel-module-source-${_nv_ver}"
source=(
    "https://github.com/CachyOS/linux/releases/download/${_srcname}/${_srcname}.tar.gz"{,.asc}
    "config"
    "modules.pc1"
    "modules.always"
    # No out-of-tree XFS patches any more: the crash investigation is finished
    # and the v3 diagnostics series (v3-0002, -0003, -0004, -0006) is dropped.
    # Its fix, args->total in xfs_parent.c, landed upstream between 7.2.6 and
    # 7.2.7. The carried patches can be read back from this file's git history.
    #
    # Apart from the BORE patch added by _cpusched below and the kbuild speedup
    # backport added in the LLVM block, the source is STOCK + DWARF debuginfo, so
    # a crash on it differs from the distro kernel only by the debug build, the
    # scheduler and that backport.
)
validpgpkeys=(
  E18447AC260021D31F3FF6C4C8A2A4774B8B63C4  # Eric Naim <dnaim@cachyos.org>
  E8B9AA39F054E30E8290D492C3C4820857F654FE  # Peter Jung <admin@ptr1337.dev>
  FA8F4EED8E0A3C02E087A18E886DC30D41BCA90F  # Peter Jung <ptr1337@cachyos.org>
)

# LLVM makedepends
if _is_lto_kernel; then
    makedepends+=(clang llvm lld)
    source+=("dkms-clang-${_major}.patch::${_patchsource}/misc/dkms-clang.patch")
    # Build-speed backport of the 7.4 Kbuild work; its header lists the 33 commits. It is
    # local to this package, so nothing fetches it and _purge_fetched_patches leaves it
    # alone. It sits after dkms-clang because both edit scripts/Makefile.warn and the
    # patch is made against the file as dkms-clang leaves it, and its b2sums entry directly
    # follows dkms-clang's. 7.4 already carries most of it, so it applies to the 7.3 series
    # only. Re-check that it applies on every 7.3.x bump: a hunk that no longer applies
    # fails prepare().
    if [ "$_major" = "7.3" ]; then
        source+=("kbuild-speedup.patch")
    fi
    BUILD_FLAGS=(
        CC=clang
        LD=ld.lld
        LLVM=1
        LLVM_IAS=1
    )
fi

# WARNING The ZFS module doesn't build with selected RT sched due to licensing issues.
if [[ "$_cpusched" = "rt" || "$_cpusched" = "rt-bore" ]]; then
    unset _build_zfs
fi

# ZFS support
if [ "$_build_zfs" = "yes" ]; then
    makedepends+=(git)
    source+=("git+https://github.com/cachyos/zfs.git#commit=ee9e4c47d2e1693b5c74ddceda8b528be3870b73")
fi


if [ "$_build_nvidia_open" = "yes" ]; then
    source+=("https://download.nvidia.com/XFree86/${_nv_open_pkg%"-$_nv_ver"}/${_nv_open_pkg}.tar.xz"
             "${_patchsource}/misc/nvidia/0001-fix-dsc-correct-RC-parameter-tables-to-match-VESA-DS.patch"
             "${_patchsource}/misc/nvidia/0002-fix-dp-add-Bigscreen-Beyond-VR-headset-to-WAR-databa.patch")
fi

# Use generated AutoFDO Profile
if [ "$_autofdo" = "yes" ] && [ -n "$_autofdo_profile_name" ]; then
    if [ -e "$_autofdo_profile_name" ]; then
        source+=("$_autofdo_profile_name")
    else
        _die "Failed to find file ${_autofdo_profile_name}"
    fi
fi

# Use generated Propeller Profile
if [ "$_propeller" = "yes" ] && [ "$_propeller_profiles" = "yes" ]; then
    source+=(propeller_cc_profile.txt
             propeller_ld_profile.txt)
fi

if [ "$_build_r8125" = "yes" ]; then
    source+=("git+https://github.com/aravance/r8125.git")
fi

## List of CachyOS schedulers
case "$_cpusched" in
    bore|rt-bore|hardened) # CachyOS Scheduler (BORE)
        source+=("0001-bore-cachy-${_major}.patch::${_patchsource}/sched/0001-bore-cachy.patch");;&
    bmq) ## Project C Scheduler
        source+=("0001-prjc-cachy-${_major}.patch::${_patchsource}/sched/0001-prjc-cachy.patch");;
    hardened) ## Hardened Patches
        source+=("0001-hardened-${_major}.patch::${_patchsource}/misc/0001-hardened.patch");;
    rt|rt-bore) ## RT patches
        source+=("0001-rt-i915-${_major}.patch::${_patchsource}/misc/0001-rt-i915.patch");;
esac

# Delete every patch fetched from kernel-patches, so makepkg downloads them fresh
# on each run (see the note above _patchsource). Runs while makepkg sources this
# file, before it looks for sources; it is a no-op for a caller that has no
# makepkg environment (refresh-config.sh sources this file under `set -u`).
_purge_fetched_patches() {
    local dir="${SRCDEST:-${startdir:-}}" entry name
    [ -n "$dir" ] || return 0
    for entry in "${source[@]}"; do
        # name::url keeps its local name; a bare url is saved under its basename.
        [[ "${entry#*::}" == "${_patchsource}"/* ]] || continue
        name="${entry%%::*}"
        [ "$name" != "$entry" ] || name="${entry##*/}"
        rm -f -- "$dir/$name"
    done
}
_purge_fetched_patches

export KBUILD_BUILD_HOST=cachyos
export KBUILD_BUILD_USER="$pkgbase"
export KBUILD_BUILD_TIMESTAMP="$(date -Ru${SOURCE_DATE_EPOCH:+d @$SOURCE_DATE_EPOCH})"

_die() { error "$@" ; exit 1; }

# Print the effective compiler launcher: sccache or ccache.
_launcher_select() {
    case "$_cc_launcher" in
        auto)
            if command -v sccache >/dev/null 2>&1; then echo sccache; else echo ccache; fi ;;
        sccache)
            command -v sccache >/dev/null 2>&1 \
                || _die "_cc_launcher=sccache but no sccache binary is on PATH. Accepted values: auto, sccache, ccache."
            echo sccache ;;
        ccache) echo ccache ;;
        *) _die "The value '$_cc_launcher' is invalid for _cc_launcher. Accepted values: auto, sccache, ccache." ;;
    esac
}

# For sccache: drop the ccache masquerade dirs from PATH (sccache keeps its own
# cache, so the two must not wrap one compile) and prefix the compiler.
_launcher_setup() {
    local launcher cc path_entry new_path="" i found=no
    launcher="$(_launcher_select)" || exit 1
    if [ "$launcher" = sccache ]; then
        local -a path_parts
        IFS=: read -ra path_parts <<< "$PATH"
        for path_entry in "${path_parts[@]}"; do
            [ "$path_entry" = /usr/lib/ccache/bin ] && continue
            new_path="${new_path:+$new_path:}$path_entry"
        done
        PATH="$new_path"
        if _is_lto_kernel; then
            cc=clang
            for i in "${!BUILD_FLAGS[@]}"; do
                if [ "${BUILD_FLAGS[$i]}" = "CC=clang" ]; then
                    BUILD_FLAGS[i]="CC=sccache /usr/bin/clang"; found=yes
                fi
            done
            [ "$found" = yes ] || BUILD_FLAGS+=("CC=sccache /usr/bin/clang")
        else
            cc=gcc
            BUILD_FLAGS+=("CC=sccache /usr/bin/gcc")
        fi
    else
        cc=$(_is_lto_kernel && echo clang || echo gcc)
    fi
    _launcher_effective="$launcher"
    msg2 "Compiler launcher: $launcher (compiler: $cc)"
}

# Print "<servers> <cpus>" from the sccache-dist scheduler, or "0 0" when the
# launcher is not sccache, distribution is disabled, or the query fails. The
# aggregate fields precede any per-server list, so the first match is the total.
_dist_probe() {
    local status servers cpus
    if [ "${_launcher_effective:-}" != sccache ]; then echo "0 0"; return 0; fi
    status="$(timeout 30 sccache --dist-status 2>/dev/null)" || { echo "0 0"; return 0; }
    servers="$(grep -o '"num_servers":[0-9]*' <<< "$status" | head -n1 | cut -d: -f2)" || true
    cpus="$(grep -o '"num_cpus":[0-9]*' <<< "$status" | head -n1 | cut -d: -f2)" || true
    if [ -z "$servers" ] || [ -z "$cpus" ]; then echo "0 0"; return 0; fi
    echo "$servers $cpus"
}

# The compiler's name for the AMD CPU this build is for, such as znver5. The kernel
# source has no Kconfig choice for the newest Zen parts, so the name is passed to the
# compiler explicitly. Unlike -march=native, which is evaluated on whichever host
# compiles, an explicit name gives every distributed builder the same target.
# Refuses a non-AMD host, since this kernel is meant to be built for AMD CPUs only.
_amd_march() {
    local vendor name
    vendor="$(awk -F': *' '/^vendor_id/ { print $2; exit }' "${_cpuinfo:-/proc/cpuinfo}" 2>/dev/null)" || true
    if [ "$vendor" != AuthenticAMD ]; then
        error "this kernel is built for AMD CPUs only, but vendor_id is '${vendor:-unknown}'. Set _processor_opt to generic_v3 (or native) to build it anyway."
        return 1
    fi
    name="$(clang -march=native -### -x c /dev/null 2>&1 | sed -n 's/.*"-target-cpu" "\([^"]*\)".*/\1/p' | head -n1)" || true
    case "$name" in
        znver[0-9]*) echo "$name" ;;
        *) error "clang reported '${name:-nothing}' for -march=native, not a Zen target; set _processor_opt explicitly"
           return 1 ;;
    esac
}

# Record whether this build distributes. The CPU target is not pinned for it: the
# default is detected by _amd_march and passed explicitly, so it is the same on every
# builder.
_dist_decide() {
    local servers cpus
    read -r servers cpus <<< "$(_dist_probe)"
    mkdir -p "$srcdir"
    if [ "${servers:-0}" -ge 1 ]; then
        echo "dist $servers $cpus" > "$srcdir/.dist-decision"
    else
        echo "local 0 0" > "$srcdir/.dist-decision"
    fi
}

# Settle launcher and job count for build(). A configure-time "local" decision
# with servers now visible means the config was not pinned for distribution, so
# fall back to ccache rather than ship non-pinned objects to other hosts.
_build_plan() {
    local mode=local servers=0 cpus=0 psrv=0 pcpus=0 march i
    local -a kept=()
    if [ -f "$srcdir/.dist-decision" ]; then
        read -r mode servers cpus < "$srcdir/.dist-decision" || true
    fi
    # The CPU target prepare() detected, passed to the compiler as an explicit -march
    # on top of the MZEN4 flag, which the later option overrides.
    if [ -s "$srcdir/.march" ]; then
        read -r march < "$srcdir/.march" || true
        BUILD_FLAGS+=("KCFLAGS=-march=$march" "KAFLAGS=-march=$march")
    fi
    # Only a -march=native config is host specific; a recorded explicit target is safe
    # to distribute even when prepare() saw no servers.
    if [ "$mode" = local ] && [ "${_launcher_effective:-}" = sccache ] && [ ! -s "$srcdir/.march" ]; then
        read -r psrv pcpus <<< "$(_dist_probe)"
        if [ "${psrv:-0}" -ge 1 ]; then
            warning "Scheduler now reports $psrv server(s) but prepare() decided local with a host-specific CPU target; building with ccache instead"
            PATH="/usr/lib/ccache/bin:$PATH"
            for i in "${!BUILD_FLAGS[@]}"; do
                case "${BUILD_FLAGS[$i]}" in
                    "CC=sccache /usr/bin/clang") kept+=("CC=clang") ;;
                    "CC=sccache /usr/bin/gcc") ;;
                    *) kept+=("${BUILD_FLAGS[$i]}") ;;
                esac
            done
            BUILD_FLAGS=("${kept[@]}")
            _launcher_effective=ccache
        fi
    fi
    _dist_servers="${servers:-0}"
    _dist_cpus="${cpus:-0}"
    if [ -n "$_make_jobs" ]; then
        _jobs="$_make_jobs"
    elif [ "$mode" = dist ]; then
        _jobs=$(( $(nproc) + _dist_cpus ))
    else
        _jobs="$(nproc)"
    fi
}

prepare() {
    _launcher_setup
    _dist_decide

    # makepkg --force (what pikaur runs) keeps src/, and a pkgrel-only bump
    # reuses the same $_srcname directory. Extraction overwrites the files in
    # the tarball but not the ones a patch created, so the next patch run hits
    # "would create the file ... which already exists" and aborts. Start from
    # the pristine tree whatever state src/ was left in.
    rm -rf -- "$_srcname"
    bsdtar -xf "${_srcname}.tar.gz"
    cd "$_srcname"

    echo "Setting version..."
    echo "-$pkgrel" > localversion.10-pkgrel
    echo "${pkgbase#linux}" > localversion.20-pkgname

    local src
    for patch in "${source[@]}"; do
        patch="${patch%%::*}"
        src="${patch##*/}"
        src="${src%.zst}"
        [[ $src = *.patch ]] || continue
        echo "Applying patch $src..."
        if [[ "$patch" == "${_patchsource}"/misc/nvidia/* ]]; then
            patch -Np1 < "../$src" -d "${srcdir}/${_nv_open_pkg}"
        else
            patch -Np1 < "../$src"
        fi
    done

    echo "Setting config..."
    cp ../config .config

    ### Select CPU optimization
    rm -f "$srcdir/.march"
    if [ -n "$_processor_opt" ]; then
        MARCH="${_processor_opt^^}"

        case "$MARCH" in
            GENERIC_V[1-4]) scripts/config -e GENERIC_CPU -d MZEN4 -d X86_NATIVE_CPU \
                --set-val X86_64_VERSION "${MARCH//GENERIC_V}";;
            ZEN4) scripts/config -d GENERIC_CPU -e MZEN4 -d X86_NATIVE_CPU;;
            NATIVE) scripts/config -d GENERIC_CPU -d MZEN4 -e X86_NATIVE_CPU;;
        esac
    else
        # No choice made: build for the CPU doing the build, named explicitly so a
        # distributed build compiles for it too. MZEN4 is only the carrier that adds
        # the Zen options; build() appends the detected -march, which overrides it.
        march="$(_amd_march)" || _die "cannot detect the CPU target"
        case "$march" in
            znver[4-9] | znver[1-9][0-9])
                scripts/config -d GENERIC_CPU -e MZEN4 -d X86_NATIVE_CPU
                echo "$march" > "$srcdir/.march"
                echo "Building for $march (detected)..." ;;
            *)
                # The source has no carrier for Zen 1 to 3, so use the closest generic level.
                echo "Detected $march, older than the MZEN4 carrier; using x86-64-v3..."
                scripts/config -e GENERIC_CPU -d MZEN4 -d X86_NATIVE_CPU --set-val X86_64_VERSION 3
                rm -f "$srcdir/.march" ;;
        esac
    fi

    ### Selecting CachyOS config
    if [ "$_cachy_config" = "yes" ]; then
        echo "Enabling CachyOS config..."
        scripts/config -e CACHY
    fi

    ### Selecting the CPU scheduler
    case "$_cpusched" in
        cachyos|bore|hardened) scripts/config -e SCHED_BORE;;
        bmq) scripts/config -e SCHED_ALT -e SCHED_BMQ;;
        eevdf) ;;
        rt) scripts/config -e PREEMPT_RT;;
        rt-bore) scripts/config -e SCHED_BORE -e PREEMPT_RT;;
        *) _die "The value $_cpusched is invalid. Choose the correct one again.";;
    esac

    echo "Selecting ${_cpusched^^} CPU scheduler..."

    ### Enable KCFI
    if [ "$_use_kcfi" = "yes" ]; then
        echo "Enabling kCFI"
        scripts/config -e ARCH_SUPPORTS_CFI_CLANG -e CFI_CLANG -e CFI_AUTO_DEFAULT
    fi

    ### Select LLVM level
    case "$_use_llvm_lto" in
        thin) scripts/config -e LTO_CLANG_THIN;;
        thin-dist) scripts/config -e LTO_CLANG_THIN_DIST;;
        full) scripts/config -e LTO_CLANG_FULL;;
        none) scripts/config -e LTO_NONE;;
        *) _die "The value '$_use_llvm_lto' is invalid. Choose the correct one again.";;
    esac

    echo "Selecting '$_use_llvm_lto' LLVM level..."

    if ! _is_lto_kernel; then
        echo "Enabling QR Code Panic for GCC Kernels"
        scripts/config --set-str DRM_PANIC_SCREEN qr_code -e DRM_PANIC_SCREEN_QR_CODE \
            --set-str DRM_PANIC_SCREEN_QR_CODE_URL https://panic.archlinux.org/panic_report# \
            --set-val CONFIG_DRM_PANIC_SCREEN_QR_VERSION 40
    fi

    ### Select tick rate
    case "$_HZ_ticks" in
        100|250|500|600|750|1000)
            scripts/config -d HZ_300 -e "HZ_${_HZ_ticks}" --set-val HZ "${_HZ_ticks}";;
        300)
            scripts/config -e HZ_300 --set-val HZ 300;;
        *)
            _die "The value $_HZ_ticks is invalid. Choose the correct one again."
    esac

    echo "Setting tick rate to ${_HZ_ticks}Hz..."

    ### Select performance governor
    if [ "$_per_gov" = "yes" ]; then
        echo "Setting performance governor..."
        scripts/config -d CPU_FREQ_DEFAULT_GOV_SCHEDUTIL \
            -e CPU_FREQ_DEFAULT_GOV_PERFORMANCE
    fi

    ### Select tick type
    case "$_tickrate" in
        periodic) scripts/config -d NO_HZ_IDLE -d NO_HZ_FULL -d NO_HZ -d NO_HZ_COMMON -e HZ_PERIODIC;;
        idle) scripts/config -d HZ_PERIODIC -d NO_HZ_FULL -e NO_HZ_IDLE  -e NO_HZ -e NO_HZ_COMMON;;
        full) scripts/config -d HZ_PERIODIC -d NO_HZ_IDLE -d CONTEXT_TRACKING_FORCE -e NO_HZ_FULL_NODEF -e NO_HZ_FULL -e NO_HZ -e NO_HZ_COMMON -e CONTEXT_TRACKING;;
        *) _die "The value '$_tickrate' is invalid. Choose the correct one again.";;
    esac

    echo "Selecting '$_tickrate' tick type..."

    ### Select preempt type

    # We should not set up the PREEMPT for RT kernels
    if [[ "$_cpusched" != "rt" && "$_cpusched" != "rt-bore" ]]; then
        case "$_preempt" in
            full) scripts/config -e PREEMPT -d PREEMPT_LAZY;;
            lazy) scripts/config -d PREEMPT -e PREEMPT_LAZY;;
            *) _die "The value '$_preempt' is invalid. Choose the correct one again.";;
        esac

        echo "Selecting '$_preempt' preempt type..."
    fi

    ### Enable O3
    if [ "$_cc_harder" = "yes" ]; then
        echo "Enabling KBUILD_CFLAGS -O3..."
        scripts/config -d CC_OPTIMIZE_FOR_PERFORMANCE \
            -e CC_OPTIMIZE_FOR_PERFORMANCE_O3
    fi

    ### Size the CPU masks for this fleet
    # Upstream ships MAXSMP, which pins NR_CPUS to 8192 and pulls in
    # CPUMASK_OFFSTACK - so every cpumask_var_t becomes a heap allocation and
    # every mask walk covers a kilobyte, on machines with 32 threads. 64 leaves
    # room to spare and lets the masks sit on the stack again. CPUMASK_OFFSTACK
    # is selected by MAXSMP, so it falls away on its own once that is off; the
    # `make config` below resolves it.
    echo "Sizing NR_CPUS for this fleet rather than MAXSMP..."
    scripts/config -d MAXSMP --set-val NR_CPUS 64

    ### Build without module signing
    # One person uses this kernel on a machine with Secure Boot off, lockdown off and
    # MODULE_SIG_FORCE unset, so nothing ever enforces a module signature and the
    # signing key bought no protection. It did cost: the key is generated inside the
    # build tree on every build, and a compile cache that returned an earlier build's
    # certs/system_certificates.o left vmlinux trusting a key no module was signed with.
    # Without signing there is no key and no certificate to go stale. Turn it back on
    # (and give it a key kept outside the tree) before enabling lockdown or Secure Boot.
    # MODULE_SIG_FORCE and the key options depend on MODULE_SIG, so the `make config`
    # below drops them. SECURITY_LOCKDOWN_LSM goes too: security/lockdown/Kconfig has
    # `select MODULE_SIG if MODULES`, so with it on the `make config` below switches
    # signing straight back on. Lockdown is not in use here (it reads [none]).
    scripts/config -d SECURITY_LOCKDOWN_LSM -d MODULE_SIG -d MODULE_SIG_ALL

    ### Do not boot with zswap in front of zram
    # Swap here is zram, and zswap ahead of it would compress every page twice
    # while breaking the compressed-page accounting zramctl reports. The
    # cmdline already carries zswap.enabled=0 and 30-zram.rules disables it on
    # zram0 init, but both are mitigations for a default this build controls
    # directly - and the udev rule in particular races anything swapped between
    # swapon and the rule firing.
    echo "Disabling zswap by default..."
    scripts/config -d ZSWAP_DEFAULT_ON -d ZSWAP_SHRINKER_DEFAULT_ON

    # Per-module BTF costs one pahole run for every module, which is a large part
    # of the module-link phase. vmlinux keeps its own BTF either way.
    if [ "$_btf_modules" = no ]; then
        echo "Disabling BTF for modules..."
        scripts/config -d DEBUG_INFO_BTF_MODULES
    fi

    # The config ships with the EFI pstore backend compiled in but disabled, so no
    # oops or panic log survives a reset unless the command line says
    # efi_pstore.pstore_disable=0. This kernel is run to catch crashes, so enable it.
    echo "Enabling the EFI pstore backend by default..."
    scripts/config -d EFI_VARS_PSTORE_DEFAULT_DISABLE

    # The base config predates the AMD Promontory 21 chipset temperature sensor and has
    # it off, and localmodconfig keeps a listed module only when the config already
    # enables it, so listing prom21_xhci in modules.always cannot turn it on by itself.
    # Enable it here, before localmodconfig runs. USB_XHCI_PCI_PROM21 follows by default.
    echo "Enabling the AMD Promontory 21 temperature sensor..."
    scripts/config -m SENSORS_PROM21_XHCI

    # The base config has NETFILTER_XT_MARK off, so iptables-nft cannot load the MARK
    # target or the mark match. tailscaled adds both (-j MARK --set-mark and
    # -m mark --mark in its ts-forward and ts-postrouting chains), fails with
    # "MARK: bad value for option --set-mark", and tailscale status reports a
    # health warning. NETFILTER_XT_TARGET_MARK is only a deprecated alias that
    # selects this option. Listing xt_mark in modules.always keeps localmodconfig
    # from dropping it, since PC1 does not load it until tailscaled asks.
    # The IPv6 half needs IP6_NF_IPTABLES, which has to be set after localmodconfig
    # (see "Options localmodconfig would switch off" below).
    echo "Enabling the netfilter MARK target and match..."
    scripts/config -m NETFILTER_XT_MARK

    # tailscaled's rp_filter workaround adds `-j CONNMARK --restore-mark` and
    # `-m connmark` in mangle/PREROUTING. The base config has NETFILTER_XT_CONNMARK off,
    # so with MARK in place tailscale status moved on to "Extension connmark revision 0
    # not supported". It depends on NF_CONNTRACK (a module here) and selects
    # NF_CONNTRACK_MARK (already built in). Listing xt_connmark in modules.always keeps
    # localmodconfig from dropping it; the IPv6 CONNMARK target needs the
    # IP6_NF_IPTABLES set below.
    echo "Enabling the netfilter CONNMARK target and match..."
    scripts/config -m NETFILTER_XT_CONNMARK

    # The base config has WIREGUARD off, so `ip link add type wireguard` fails with
    # "Unknown device type" and wg-quick cannot bring up a plain WireGuard profile or
    # WiFiman Desktop's Teleport tunnel (its daemon logs TELEPORT_WG_START_FAILED).
    # WireGuard has no userspace fallback that is reachable here: wg-quick only falls
    # back to wireguard-go when a binary of that name is on PATH. WIREGUARD selects
    # NET_UDP_TUNNEL, DST_CACHE and the Curve25519 and ChaCha20-Poly1305 library
    # options, so none of them needs its own line. Listing wireguard in modules.always
    # keeps localmodconfig from dropping it, since PC1 loads it only when a tunnel is
    # brought up.
    echo "Enabling WireGuard..."
    scripts/config -m WIREGUARD

    # wg-quick sets up a full tunnel (an AllowedIPs entry ending in /0) with an nft
    # table whose raw chain holds `fib saddr type != local drop`. The base config has
    # NFT_FIB_IPV4 and NFT_FIB_IPV6 off, so nft answers "Could not process rule: No such
    # file or directory", wg-quick exits 1 after it has built the interface, and
    # WiFiman Desktop reports TELEPORT_WG_START_FAILED (reproduced in a throwaway
    # namespace: the same ruleset loads once the fib line is removed). NFT_FIB_IPV4 and
    # NFT_FIB_IPV6 select NFT_FIB. wg-quick builds its table in the ip and ip6 families,
    # so NFT_FIB_INET is not needed for it; it is enabled anyway so an inet-family fib
    # rule works too. NETFILTER_XT_MATCH_COMMENT is what wg-quick's iptables branch
    # (used when no nft binary is installed) and iptables-nft rules with a comment
    # need. Listing the matching modules in modules.always keeps localmodconfig from
    # dropping them, since PC1 loads them only when a full tunnel comes up.
    # A dress rehearsal of the vendor wg-quick full-tunnel path (fwmark, ip rules,
    # table 51820 routes, the sysctl, the nft mark rules and the teardown) passed on
    # the 7.3.8-3 kernel in a throwaway namespace with only the fib rule removed, so
    # nothing else in that path needs a kernel option.
    echo "Enabling the nftables fib expression and the iptables comment match..."
    scripts/config -m NFT_FIB_IPV4
    scripts/config -m NFT_FIB_IPV6
    scripts/config -m NFT_FIB_INET
    scripts/config -m NETFILTER_XT_MATCH_COMMENT

    ### CI-only stuff
    if _is_ci_build; then
        echo "Detected build inside CI"

        scripts/config \
            -d CC_OPTIMIZE_FOR_PERFORMANCE_O3 \
            -e CC_OPTIMIZE_FOR_SIZE \
            -d DEBUG_KERNEL \
            -e DEBUG_INFO_REDUCED
    fi

    ### Enable bbr3
    if [ "$_tcp_bbr3" = "yes" ]; then
        echo "Disabling TCP_CONG_CUBIC..."
        scripts/config -m TCP_CONG_CUBIC \
            -d DEFAULT_CUBIC \
            -e TCP_CONG_BBR \
            -e DEFAULT_BBR \
            --set-str DEFAULT_TCP_CONG bbr \
            -m NET_SCH_FQ_CODEL \
            -e NET_SCH_FQ \
            -d CONFIG_DEFAULT_FQ_CODEL \
            -e CONFIG_DEFAULT_FQ
    fi

    ### Select THP
    case "$_hugepage" in
        always) scripts/config -d TRANSPARENT_HUGEPAGE_MADVISE -e TRANSPARENT_HUGEPAGE_ALWAYS;;
        madvise) scripts/config -d TRANSPARENT_HUGEPAGE_ALWAYS -e TRANSPARENT_HUGEPAGE_MADVISE;;
        *) _die "The value '$_hugepage' is invalid. Choose the correct one again.";;
    esac

    echo "Selecting '$_hugepage' TRANSPARENT_HUGEPAGE config..."

    # Enable Clang AutoFDO
    # Add additonal check if Thin or Full LTO is enabled otherwise die
    if [ "$_autofdo" = "yes" ]; then
        scripts/config -e AUTOFDO_CLANG
    fi

    if [ "$_autofdo" = "yes" ] && [ -n "$_autofdo_profile_name" ]; then
        echo "AutoFDO profile has been found..."
        BUILD_FLAGS+=(CLANG_AUTOFDO_PROFILE="${srcdir}/${_autofdo_profile_name}")
    fi

    # Propeller Optimization
    if [ "$_propeller" = "yes" ]; then
        scripts/config -e PROPELLER_CLANG
    fi

    if [ "$_propeller" = "yes" ] && [ "$_propeller_profiles" = "yes" ]; then
        echo "Propeller profile has been found..."
        BUILD_FLAGS+=(CLANG_PROPELLER_PROFILE_PREFIX="${srcdir}/propeller")
    fi

    ### Optionally use running kernel's config
    # code originally by nous; http://aur.archlinux.org/packages.php?ID=40191
    if [ "$_use_current" = "yes" ]; then
        if [[ -s /proc/config.gz ]]; then
            echo "Extracting config from /proc/config.gz..."
            # modprobe configs
            zcat /proc/config.gz > ./.config
        else
            warning "Your kernel was not compiled with IKPROC!"
            warning "You cannot read the current config!"
            warning "Aborting!"
            exit
        fi
    fi

    ### Optionally load needed modules for the make localmodconfig
    # See https://aur.archlinux.org/packages/modprobed-db
    if [ "$_localmodcfg" = "yes" ]; then
        local _modlist="${_localmodcfg_path:-$srcdir/modules.pc1}"
        if [ -e "$_modlist" ]; then
            echo "Running Steven Rostedt's make localmodconfig now"
            # localmodconfig reads one file, so the always-kept modules are merged in.
            cat "$_modlist" "$srcdir/modules.always" > "$srcdir/modules.merged"
            # The base config predates some symbols (GPIO_BT8XX, SND_SE6X today), and
            # localmodconfig ends in `conf --oldconfig`, which asks about every new symbol
            # on a terminal. A build run from one (pikaur, makepkg in a shell) stops on
            # the first prompt; a detached build only got through because its closed stdin
            # made conf take each default. Feed empty answers so both behave the same.
            yes "" | make "${BUILD_FLAGS[@]}" LSMOD="$srcdir/modules.merged" localmodconfig
        else
            _die "No module list found at $_modlist"
        fi
    fi

    ### Options localmodconfig would switch off
    # xt_mark.c registers the IPv4 MARK target unconditionally but the IPv6 one only
    # under CONFIG_IP6_NF_IPTABLES, which the base config leaves off. Without it
    # ip6tables still fails to add tailscaled's MARK rule ("MARK: bad value for option
    # --set-mark") while the same iptables rule loads. localmodconfig turns off every
    # =m option it cannot tie to a module it keeps, and this one has no module of its
    # own: xt_mark.c tests it with #if, not depends or select. Setting it earlier lost
    # it (the 7.3.5-4 build ended with "# CONFIG_IP6_NF_IPTABLES is not set"), so it is
    # set here, after localmodconfig, and the `make config` below resolves it.
    # IP6_NF_IPTABLES gates the v6 sub-options and selects only NETFILTER_XTABLES; its
    # sub-options default off here (NETFILTER_ADVANCED=y). -m, not -e: =y would select
    # XTABLES to built-in.
    echo "Enabling IP6_NF_IPTABLES for the IPv6 MARK target..."
    scripts/config -m IP6_NF_IPTABLES
    # Turning that gate on exposes 13 IPv6 match and target options the config has
    # never seen (IP6_NF_MATCH_*, IP6_NF_TARGET_*), and the `make prepare` below asks
    # about each one on a terminal, which stops a build run from one (pikaur, makepkg
    # in a shell). olddefconfig takes every default without asking; they are all n here.
    make "${BUILD_FLAGS[@]}" olddefconfig

    ### Rewrite configuration
    echo "Rewrite configuration..."
    make "${BUILD_FLAGS[@]}" prepare
    yes "" | make "${BUILD_FLAGS[@]}" config >/dev/null
    diff -u ../config .config || :

    ### Prepared version
    make -s kernelrelease > version
    echo "Prepared $pkgbase version $(<version)"

    ### Running make nconfig
    [ "$_makenconfig" = "yes" ] && make "${BUILD_FLAGS[@]}" nconfig

    ### Running make xconfig
    [ "$_makexconfig" = "yes" ] &&  make "${BUILD_FLAGS[@]}" xconfig

    ### Save configuration for later reuse
    echo "Save configuration for later reuse..."
    local basedir="$(dirname "$(readlink "${srcdir}/config")")"
    cat .config > "${basedir}/config-${pkgver}-${pkgrel}${pkgbase#linux}"
}

_sign_modules() {
    local config="${srcdir}/${_srcname}/.config"

    if [ "$_use_llvm_lto" != "none" ]; then
        local strip_bin="llvm-strip"
    else
        local strip_bin="strip"
    fi

    # Stripping invalidates a signature, so signing (when it is on) comes after it.
    if ! grep -q '^CONFIG_MODULE_SIG=y' "$config"; then
        msg2 "Stripping modules in $1 (module signing is off)"
        find "$1" -type f -name '*.ko' -print -exec "${strip_bin}" --strip-debug '{}' \;
        return
    fi

    msg2 "Signing modules in $1"
    local sign_script="${srcdir}/${_srcname}/scripts/sign-file"
    local sign_key="$(grep -Po 'CONFIG_MODULE_SIG_KEY="\K[^"]*' "$config")"
    if [[ ! "$sign_key" =~ ^/ ]]; then
        sign_key="${srcdir}/${_srcname}/${sign_key}"
    fi
    local sign_cert="${srcdir}/${_srcname}/certs/signing_key.x509"
    local hash_algo="$(grep -Po 'CONFIG_MODULE_SIG_HASH="\K[^"]*' "$config")"

    find "$1" -type f -name '*.ko' -print \
        -exec "${strip_bin}" --strip-debug '{}' \; \
        -exec "${sign_script}" "${hash_algo}" "${sign_key}" "${sign_cert}" '{}' \;
}

build() {
    _launcher_setup
    _build_plan
    cd "$_srcname"
    msg2 "Build: launcher=${_launcher_effective} jobs=${_jobs} servers=${_dist_servers} cpus=${_dist_cpus}"
    [ "${_launcher_effective}" != sccache ] || sccache --zero-stats || true
    make "${BUILD_FLAGS[@]}" -j"${_jobs}" all
    [ "${_launcher_effective}" != sccache ] || sccache --show-stats || true

    if ! _is_ci_build; then
        # With makepkg's CFLAGS exported (-Werror=format-security among them) this
        # step printed "cc1: error: -Wformat-security ignored without -Wformat" in
        # the 7.3.3-2 build log. The kernel's tools build brings its own flags, the
        # same way the nvidia step below clears them.
        CFLAGS= CXXFLAGS= LDFLAGS= make -C tools/bpf/bpftool vmlinux.h feature-clang-bpf-co-re=1
    fi

    local MODULE_FLAGS=(
       KERNEL_UNAME="${_kernuname}"
       IGNORE_PREEMPT_RT_PRESENCE=1
       SYSSRC="${srcdir}/${_srcname}"
       SYSOUT="${srcdir}/${_srcname}"
    )

    if [ "$_build_nvidia_open" = "yes" ]; then
        cd "${srcdir}/${_nv_open_pkg}"
        MODULE_FLAGS+=(IGNORE_CC_MISMATCH=yes)
        CFLAGS= CXXFLAGS= LDFLAGS= make "${BUILD_FLAGS[@]}" "${MODULE_FLAGS[@]}" -j"$(nproc)" modules
    fi

    if [ "$_build_zfs" = "yes" ]; then
        cd ${srcdir}/"zfs"

        local CONFIGURE_FLAGS=()
        [ "$_use_llvm_lto" != "none" ] && CONFIGURE_FLAGS+=("KERNEL_LLVM=1")

        ./autogen.sh
        sed -i "s|\$(uname -r)|${_kernuname}|g" configure
        ./configure "${CONFIGURE_FLAGS[@]}" --prefix=/usr --sysconfdir=/etc --sbindir=/usr/bin \
            --libdir=/usr/lib --datadir=/usr/share --includedir=/usr/include \
            --with-udevdir=/lib/udev --libexecdir=/usr/lib/zfs --with-config=kernel \
            --with-linux="${srcdir}/$_srcname"
        make "${BUILD_FLAGS[@]}"
    fi

    if [ "$_build_r8125" = "yes" ]; then
        cd "${srcdir}/r8125"
        make "${BUILD_FLAGS[@]}" KERNELDIR="$srcdir/$_srcname" modules
    fi

}

_package() {
    pkgdesc="The $pkgdesc kernel and modules"
    depends=('coreutils' 'kmod' 'initramfs')
    optdepends=('wireless-regdb: to set the correct wireless channels of your country'
                'linux-firmware: firmware images needed for some devices'
                'modprobed-db: Keeps track of EVERY kernel module that has ever been probed - useful for those of us who make localmodconfig'
                'scx-scheds: to use sched-ext schedulers'
                "kernel-modules-hook: keeps the running kernel's /usr/lib/modules tree through an upgrade, so modules not yet loaded still load until the reboot")
    provides=(VIRTUALBOX-GUEST-MODULES WIREGUARD-MODULE KSMBD-MODULE V4L2LOOPBACK-MODULE NTSYNC-MODULE VHBA-MODULE ADIOS-MODULE)
    # No linux-cachyos-lto provides/replaces here: this package is meant to sit
    # permanently alongside stock linux-cachyos, not supersede it. The stock
    # package is itself an LTO build and provides linux-cachyos-lto, so
    # declaring replaces=(linux-cachyos-lto) here made pacman treat this
    # install as wanting to remove linux-cachyos.

    cd "$_srcname"

    local modulesdir="$pkgdir/usr/lib/modules/$(<version)"

    echo "Installing boot image..."
    # systemd expects to find the kernel here to allow hibernation
    # https://github.com/systemd/systemd/commit/edda44605f06a41fb86b7ab8128dcf99161d2344
    install -Dm644 "$(make -s image_name)" "$modulesdir/vmlinuz"

    # Used by mkinitcpio to name the kernel
    echo "$pkgbase" | install -Dm644 /dev/stdin "$modulesdir/pkgbase"

    echo "Installing modules..."
    ZSTD_CLEVEL=19 make "${BUILD_FLAGS[@]}" INSTALL_MOD_PATH="$pkgdir/usr" INSTALL_MOD_STRIP=1 \
        DEPMOD=/doesnt/exist  modules_install  # Suppress depmod

    # remove build links
    rm "$modulesdir"/build
}

_package-headers() {
    pkgdesc="Headers and scripts for building modules for the $pkgdesc kernel"
    depends=(binutils
      glibc
      libelf
      libgcc
      openssl
      pahole
      xxhash
      zlib
      zstd
     "${pkgbase}")
    provides=(LINUX-HEADERS)

    if _is_lto_kernel; then
        # The 1.32-2 floor mirrors upstream CachyOS. The 7.3 source itself needs
        # pahole 1.22 for BTF (lib/Kconfig.debug) and 1.31 for the layout feature
        # (scripts/Makefile.btf); why upstream pins the exact build is not
        # recorded here. DKMS builds against these headers run pahole per module.
        depends+=(clang llvm lld 'pahole>=1:1.32-2')
    fi

    cd "${_srcname}"
    local builddir="$pkgdir/usr/lib/modules/$(<version)/build"

    echo "Installing build files..."
    install -Dt "$builddir" -m644 .config Makefile Module.symvers System.map \
        localversion.* version vmlinux

    if ! _is_ci_build; then
        install -Dt "$builddir" -m644 tools/bpf/bpftool/vmlinux.h
    fi

    install -Dt "$builddir/kernel" -m644 kernel/Makefile
    install -Dt "$builddir/arch/x86" -m644 arch/x86/Makefile
    cp -t "$builddir" -a scripts
    ln -srt "$builddir" "$builddir/scripts/gdb/vmlinux-gdb.py"

    # required when STACK_VALIDATION is enabled
    install -Dt "$builddir/tools/objtool" tools/objtool/objtool

    # required when DEBUG_INFO_BTF_MODULES is enabled
    if [ -f tools/bpf/resolve_btfids/resolve_btfids ]; then
        install -Dt "$builddir/tools/bpf/resolve_btfids" tools/bpf/resolve_btfids/resolve_btfids
    fi

    echo "Installing headers..."
    cp -t "$builddir" -a include
    cp -t "$builddir/arch/x86" -a arch/x86/include
    install -Dt "$builddir/arch/x86/kernel" -m644 arch/x86/kernel/asm-offsets.s

    install -Dt "$builddir/drivers/md" -m644 drivers/md/*.h
    install -Dt "$builddir/net/mac80211" -m644 net/mac80211/*.h

    # https://bugs.archlinux.org/task/13146
    install -Dt "$builddir/drivers/media/i2c" -m644 drivers/media/i2c/msp3400-driver.h

    # https://bugs.archlinux.org/task/20402
    install -Dt "$builddir/drivers/media/usb/dvb-usb" -m644 drivers/media/usb/dvb-usb/*.h
    install -Dt "$builddir/drivers/media/dvb-frontends" -m644 drivers/media/dvb-frontends/*.h
    install -Dt "$builddir/drivers/media/tuners" -m644 drivers/media/tuners/*.h

    # https://bugs.archlinux.org/task/71392
    install -Dt "$builddir/drivers/iio/common/hid-sensors" -m644 drivers/iio/common/hid-sensors/*.h

    echo "Installing KConfig files..."
    find . -name 'Kconfig*' -exec install -Dm644 {} "$builddir/{}" \;

    # Install .rmeta files if they exist
    if compgen -G "rust/*.rmeta" 1>/dev/null; then
        install -Dt "$builddir/rust" -m644 rust/*.rmeta
    fi

    # Install .so files if they exist
    if compgen -G "rust/*.so" 1>/dev/null; then
        install -Dt "$builddir/rust" rust/*.so
    fi

    # Install generated Rust files
    if [ -d rust/kernel ]; then
        while IFS= read -r -d "" _gen; do
            install -Dm644 "$_gen" "$builddir/$_gen"
        done < <(find rust -type f -name 'generated_*.rs' -print0)
    fi

    echo "Installing unstripped VDSO..."
    make INSTALL_MOD_PATH="$pkgdir/usr" vdso_install \
      link=  # Suppress build-id symlinks

    echo "Removing unneeded architectures..."
    local arch
    for arch in "$builddir"/arch/*/; do
        [[ $arch = */x86/ ]] && continue
        echo "Removing $(basename "$arch")"
        rm -r "$arch"
    done

    echo "Removing documentation..."
    rm -r "$builddir/Documentation"

    echo "Removing broken symlinks..."
    find -L "$builddir" -type l -printf 'Removing %P\n' -delete

    echo "Removing loose objects..."
    find "$builddir" -type f -name '*.o' -printf 'Removing %P\n' -delete

    echo "Stripping build tools..."
    local file
    while read -rd '' file; do
        case "$(file -Sib "$file")" in
            application/x-sharedlib\;*)      # Libraries (.so)
                strip -v $STRIP_SHARED "$file" ;;
            application/x-archive\;*)        # Libraries (.a)
                strip -v $STRIP_STATIC "$file" ;;
            application/x-executable\;*)     # Binaries
                strip -v $STRIP_BINARIES "$file" ;;
            application/x-pie-executable\;*) # Relocatable binaries
                strip -v $STRIP_SHARED "$file" ;;
        esac
    done < <(find "$builddir" -type f -perm -u+x ! -name vmlinux -print0)

    echo "Stripping vmlinux..."
    strip -v $STRIP_STATIC "$builddir/vmlinux"

    echo "Adding symlink..."
    mkdir -p "$pkgdir/usr/src"
    ln -sr "$builddir" "$pkgdir/usr/src/$pkgbase"
}

_package-dbg(){
    pkgdesc="Non-stripped vmlinux file for the $pkgdesc kernel"
    depends=("${pkgbase}-headers")

    cd "${_srcname}"
    mkdir -p "$pkgdir/usr/src/debug/${pkgbase}"
    install -Dt "$pkgdir/usr/src/debug/${pkgbase}" -m644 vmlinux
}

_package-zfs(){
    pkgdesc="zfs module for the $pkgdesc kernel"
    depends=('pahole' "${pkgbase}=${_kernver}")
    provides=('ZFS-MODULE')
    license=('CDDL')

    cd "$_srcname"
    local modulesdir="$pkgdir/usr/lib/modules/$(<version)/extramodules"

    cd "${srcdir}/zfs"
    install -dm755 "${modulesdir}"
    install -m644 module/*.ko "${modulesdir}"

    _sign_modules "${modulesdir}"
    find "$pkgdir" -name '*.ko' -exec zstd --rm -19 -T0 {} +
    #  sed -i -e "s/EXTRAMODULES='.*'/EXTRAMODULES='${pkgver}-${pkgbase}'/" "$startdir/zfs.install"
}

_package-nvidia-open(){
    pkgdesc="nvidia open modules of ${_nv_ver} driver for the ${pkgbase} kernel"
    depends=("$pkgbase=$_kernver" "nvidia-utils=${_nv_ver}" "libglvnd")
    provides=('NVIDIA-MODULE')
    conflicts=("$pkgbase-nvidia")
    license=('MIT AND GPL-2.0-only')

    cd "$_srcname"
    local modulesdir="$pkgdir/usr/lib/modules/$(<version)/extramodules"

    cd "${srcdir}/${_nv_open_pkg}"
    install -dm755 "${modulesdir}"
    install -m644 kernel-open/*.ko "${modulesdir}"
    install -Dt "$pkgdir/usr/share/licenses/${pkgname}" -m644 COPYING

    _sign_modules "${modulesdir}"
    find "$pkgdir" -name '*.ko' -exec zstd --rm -19 -T0 {} +
}

_package-r8125() {
    pkgdesc="r8125 modules for the $pkgbase kernel"
    depends=("$pkgbase=$_kernver")
    license=('GPL-2.0-only')

    cd "$_srcname"
    local modulesdir="$pkgdir/usr/lib/modules/$(<version)/extramodules"

    cd "${srcdir}/r8125"
    install -dm755 "${modulesdir}"
    install -m644 src/*.ko "${modulesdir}"

    _sign_modules "${modulesdir}"
    find "$pkgdir" -name '*.ko' -exec zstd --rm -19 -T0 {} +

    # Blacklist r8169 so that r8125 is used instead
    install -dm755 "${pkgdir}/usr/lib/modprobe.d"
    echo "install r8169 /usr/bin/modprobe r8125 || /usr/bin/modprobe --ignore-install r8169" > "${pkgdir}/usr/lib/modprobe.d/${pkgname}.conf"
}

pkgname=("$pkgbase")
[ "$_build_debug" = "yes" ] && pkgname+=("$pkgbase-dbg")
pkgname+=("$pkgbase-headers")
[ "$_build_zfs" = "yes" ] && pkgname+=("$pkgbase-zfs")
[ "$_build_nvidia_open" = "yes" ] && pkgname+=("$pkgbase-nvidia-open")
[ "$_build_r8125" = "yes" ] && pkgname+=("$pkgbase-r8125")
for _p in "${pkgname[@]}"; do
    eval "package_$_p() {
    $(declare -f "_package${_p#$pkgbase}")
    _package${_p#$pkgbase}
    }"
done

b2sums=('2b3b4456bee9b7d19fc05727e32f87cdd0fc2a13bea7101ada416947a0e44ecf7d1c5ce1034fce02a51555178cc70ea61c37949e1f5f32c75b1fefc5542fdc14'
        'SKIP'
        'f859de41bc69bd45bedeeb8688424eaee7182453f2f8cf05620b0dba0bd57fd7c8746591741681ada6b9e247a2fbb39800915e50fe2d42b5e326c0c91e164152'
        '4103183a51f761fcc79e38dd6c48560a1bc7e7bd952bdaa5c2fbe0bf5e1ed593f896c00cfa2ce031ce720654c2078ecdb37d6c586417c75db7356569f44cb850'
        'a1ffb75e9f27f726ad6d3477ecf556514c71a5c28af43fcbf286cea96c34110c4d4f2ad263c7e3cf2ad6561eb8bb9509eaaff6497e0e312299d01bf9c3fa39ec'
        'c992567bd7dd8553432be496ffa1c17e2f5ebe9c7edb51945cf977e1b742dd6517c210d8843bb82744ca705efd07f8027cd7dde41b50215ebd707a34aa81462e'
        '22335114e75c5d84a816db4022fe41e1c494b8ac9cc1c41ff3a60815f45f61fb2f6a6c601e607dbe5f5bbf99b18180a35ed1a32b3dffdadba1b56ab28f909f84')

# One entry per source, in source order. The BORE patch is the last source and is
# fetched only for the bore family, so its sum is appended only then; a scheduler
# whose patches have no sum here fails makepkg's length check instead of building
# unchecked. Appended by index, not with `b2sums+=(`: updpkgsums (run by aurgen)
# treats any line starting `b2sums+=` as the array and deletes it along with the
# lines after it. It still rewrites the array above to the sums of the current
# _cpusched, so build with _cpusched=bore only after checking this block survived.
case "$_cpusched" in
    bore|rt-bore|hardened)
        b2sums[${#b2sums[@]}]='04cca5d4811dce379776c124469cb69f5275e7eaa61401da9e23077d0d60d4d06b85b646292b6db4639541d70b4283f732b102c1168d6d29e16f8cccc695e205';;
esac
