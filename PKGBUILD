# Maintainer: ELECTRO
pkgname=tempest-selinux-policy
pkgver=0.0.1
pkgrel=20261020
_revision=dcedb06d365001069ebbaf2b3582d197669f2279
pkgdesc='TEMPEST modular Arch SELinux reference policy with Podman MCS support'
url='https://github.com/ItzELECTR0/tempest-selinux'
arch=(any)
license=('GPL-2.0-only')
groups=(selinux)
provides=("selinux-refpolicy-arch=$pkgver")
conflicts=(selinux-refpolicy-arch selinux-refpolicy-arch-mcs-git selinux-policy-tempest-git)
depends=('policycoreutils>=3.9')
makedepends=(git 'python>=3.10' 'checkpolicy>=3.9' 'semodule-utils>=3.9')
checkdepends=('libsepol>=3.9' setools)
optdepends=('tempest-selinux-utils: manage logins and maintain user runtime labels')
install="$pkgname.install"
_patches=(
    patches/0001-desktop-sessions-and-syncthing.patch
    patches/0002-systemd-and-libvirt-service-lookups.patch
    patches/0003-podman-monitor-pipes-and-quadlet.patch
    patches/0005-optional-container-pipe-metadata.patch
    patches/0006-rootless-podman-user-role.patch
    patches/0008-zram-makefs-limits.patch
    patches/0010-powershell-login-shell.patch
    patches/0011-user-administration.patch
    patches/0012-boolean-reader.patch
    patches/0013-polkit-password-helper.patch
)
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.xz")
sha256sums=('16a147f24c01110d5283befca6b698bbb42cbf8f5c8eb9d323e544060ec2cba7')

_make_policy() {
    make NAME=tempest TYPE=mcs DISTRO=arch SYSTEMD=y UBAC=n \
        MONOLITHIC=n DIRECT_INITRC=n MCS_CATS=1024 WERROR=y QUIET=y "$@"
}

prepare() {
    cp "$srcdir/$pkgname-$pkgver/config" .
    cp "$srcdir/$pkgname-$pkgver/policy-sync" .
    cp "$srcdir/$pkgname-$pkgver/10-tempest.conf" .
    cp "$srcdir/$pkgname-$pkgver/tempest-nvidia.conf" .
    cp "$srcdir/$pkgname-$pkgver/sources.sha256" .
    cp "$srcdir/$pkgname-$pkgver/refpolicy.tar" .
    _prepare_tree
}

_prepare_tree() {
    local patch tree
    (cd "$srcdir/$pkgname-$pkgver" && sha256sum --strict -c "$srcdir/sources.sha256")
    cp "$srcdir/$pkgname-$pkgver/tests/check-policy.c" "$srcdir/"
    tree=$(mktemp -d "$srcdir/refpolicy.XXXXXXXX")
    tar -xf "$srcdir/refpolicy.tar" -C "$tree"
    ln -sfnT "$tree" "$srcdir/tree"
    cd "$tree"
    git init -q
    for patch in "${_patches[@]}"; do
        git apply --whitespace=error "$srcdir/$pkgname-$pkgver/$patch"
    done
    install -m644 "$srcdir/$pkgname-$pkgver"/module/tempest.{te,if,fc} policy/modules/apps/
    _make_policy conf
}
build() {
    cd "$srcdir/tree"
    _make_policy all
    # semodule and setfiles need a private store with the correct label even
    # when validating offline. Only label the empty directory created here.
    if [[ $(getenforce) == Enforcing ]]; then
        if [[ ! -e tmp/policy_root ]]; then
            mkdir -m700 tmp/policy_root
            chcon -t semanage_store_t tmp/policy_root
        fi
    fi
    _make_policy validate
}

check() {
    cd "$srcdir/tree"
    local policy
    policy=$(_make_policy --no-print-directory --eval='print-policy: ; @echo $(policy_bin)' print-policy)
    # The policydb test API is supplied by the static archive on Arch.
    cc -Wall -Wextra "$srcdir/check-policy.c" -l:libsepol.a -o "$srcdir/check-policy"
    "$srcdir/check-policy" "$policy"
    [[ -s tempest.pp ]] || return 1
    local transitions name
    transitions=$(sesearch -T -t device_t -c chr_file "$policy")
    for name in nvidia{0..7} nvidiactl nvidia-modeset nvidia-uvm nvidia-uvm-tools; do
        grep -Fxq "type_transition udev_t device_t:chr_file xserver_misc_device_t $name;" <<< "$transitions" || return 1
        grep -Fxq "type_transition initrc_t device_t:chr_file xserver_misc_device_t $name;" <<< "$transitions" || return 1
    done
    if grep -Fq 'type_transition user_t device_t:chr_file xserver_misc_device_t nvidia' <<< "$transitions"; then
        return 1
    fi
    local contexts="${policy%/policy/*}/contexts/files/file_contexts"
    local tools='/home/tempest-test/.local/share/Steam/compatibilitytools.d/Proton Test'
    local drivers='/home/tempest-test/Gaming/SteamLibrary/steamapps/compatdata/123/pfx/drive_c/windows/system32/drivers'
    local -a lookup=(matchpathcon -m file -n -f "$contexts")
    [[ $("${lookup[@]}" /usr/lib/tempest/read-booleans) == *:semanage_exec_t:* ]] || return 1
    [[ $("${lookup[@]}" /usr/lib/tempest/read-booleans-test) != *:semanage_exec_t:* ]] || return 1
    [[ $("${lookup[@]}" /usr/lib/polkit-1/polkit-agent-helper-1) == *:policykit_auth_exec_t:* ]] || return 1
    [[ $("${lookup[@]}" /usr/bin/unix_chkpwd) == *:chkpwd_exec_t:* ]] || return 1
    [[ $("${lookup[@]}" /usr/bin/doas) == *:sudo_exec_t:* ]] || return 1
    [[ $("${lookup[@]}" /usr/bin/sudo) == *:sudo_exec_t:* ]] || return 1
    [[ $("${lookup[@]}" /usr/bin/doas-test) == *:bin_t:* ]] || return 1
    [[ $("${lookup[@]}" /run/doas/credential) == *:pam_runtime_t:* ]] || return 1
    [[ $("${lookup[@]}" /var/lib/tempest/pending) == *:tempest_profile_state_t:* ]] || return 1
    [[ $("${lookup[@]}" /var/lib/tempest-test/pending) != *:tempest_profile_state_t:* ]] || return 1
    [[ $("${lookup[@]}" /usr/lib/powershell/pwsh) == *:shell_exec_t:* ]] || return 1
    [[ $("${lookup[@]}" /usr/lib/powershell/libcoreclr.so) == *:lib_t:* ]] || return 1
    [[ $("${lookup[@]}" "$tools/files/lib/wine/nvidia-libs/nvml/wine/x86_64-windows/nvml.dll") == *:tempest_steam_runtime_t:* ]] || return 1
    [[ $("${lookup[@]}" "$drivers/sharedgpures.sys") == *:tempest_proton_graphics_t:* ]] || return 1
    [[ $("${lookup[@]}" "$drivers/other.sys") == *:user_home_t:* ]] || return 1
    local runner
    for runner in "$tools/files" \
        '/home/tempest-test/Gaming/SteamLibrary/steamapps/common/Proton Experimental/files' \
        '/home/tempest-test/.local/share/Steam/steamapps/common/Proton 9/dist' \
        /home/tempest-test/.local/share/{umu/compatibilitytools.d,lutris/runners/wine,bottles/runners}/Test \
        /home/tempest-test/.config/heroic/tools/{proton,wine}/Test; do
        [[ $("${lookup[@]}" "$runner/bin/wine") == *:tempest_wine_loader_t:* ]] || return 1
        [[ $("${lookup[@]}" "$runner/lib64/wine/x86_64-unix/wine64-preloader") == *:tempest_wine_loader_t:* ]] || return 1
        [[ $("${lookup[@]}" "$runner/bin/winecfg") != *:tempest_wine_loader_t:* ]] || return 1
    done
    [[ $("${lookup[@]}" /home/tempest-test/Games/Test/bin/wine) != *:tempest_wine_loader_t:* ]] || return 1
    [[ $("${lookup[@]}" /usr/bin/wine) == *:wine_exec_t:* ]] || return 1
}

package() {
    cd "$srcdir/tree"
    _make_policy DESTDIR="$pkgdir" PKGNAME=tempest install install-headers install-docs
    install -Dm644 "$srcdir/policy-sync" "$pkgdir/usr/lib/tempest/policy-sync"
    install -Dm644 "$srcdir/config" "$pkgdir/etc/selinux/config.tempest"
    install -Dm644 "$srcdir/10-tempest.conf" "$pkgdir/etc/mkinitcpio.conf.d/10-tempest.conf"
    install -Dm644 "$srcdir/tempest-nvidia.conf" "$pkgdir/usr/lib/tmpfiles.d/tempest-nvidia.conf"
    install -d -m755 "$pkgdir/var/lib/selinux"
}
