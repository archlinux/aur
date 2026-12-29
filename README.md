# winapps-libvirt-vm

Creates the Windows 11 virtual machine that [WinApps](https://github.com/winapps-org/winapps)
needs when it is used with libvirt, by doing what the WinApps guide
[`docs/libvirt.md`](https://github.com/winapps-org/winapps/blob/main/docs/libvirt.md)
describes, without the clicking:

    winapps-libvirt-vm

It asks for the Windows 11 ISO, a Windows user name and password, and the size
of the machine, then

1. prepares the host: groups, libvirt daemon, `default` network and storage
   pool, `LIBVIRT_DEFAULT_URI`, and the firewall if `ufw` is in the way.
   It asks before every change that needs root rights;
2. defines the virtual machine with the settings of the guide;
3. installs Windows without questions (VirtIO disk driver, local account, no
   network or Microsoft-account screens);
4. inside Windows, installs the VirtIO guest tools with the QEMU Guest Agent
   and runs WinApps' `install.bat`;
5. removes the installation media, starts Windows and checks that the guest
   agent and Remote Desktop answer;
6. writes `~/.config/winapps/winapps.conf` if there is none yet. An existing
   one is never changed.

Afterwards, run `winapps-setup --user`.

You need a Windows 11 ISO from <https://www.microsoft.com/software-download/windows11>.
It contains several editions; Pro is installed. Windows is not activated, which
you can do later in Windows with your own key. `winapps-libvirt-vm --help` lists
the options, with which the whole run can also be scripted.

## What it changes on your system

Installing the package only copies its files. Everything else happens when
you run `winapps-libvirt-vm`, and each change to the system is made only
after you have agreed to it (with `--yes`, without asking). Commands that
need root rights all go through one function, `as_root`, which prints the
command before running it (with `sudo`, or `run0` or `su` without it):

- adds you to the groups `libvirt` and `kvm` (`usermod`);
- enables and starts `libvirtd.service`;
- with `ufw` active, adds `firewall_backend = "iptables"` to
  `/etc/libvirt/network.conf` and restarts the libvirt daemon;
- adds `LIBVIRT_DEFAULT_URI="qemu:///system"` to `/etc/environment`;
- if an ISO lies in a folder the emulator cannot reach, lets the emulator's
  user pass through the folders above it (`setfacl`, as virt-manager does).

Through libvirt, without root rights, it starts the `default` network and
storage pool, sets both to start with the daemon, and creates the virtual
machine and its disk. In your home folder it reads
`~/.config/winapps/winapps.conf` and writes that file only if it is missing.

It downloads nothing. Its only network connection is to the Remote Desktop
port of the new virtual machine, to check that Windows answers.

## Where it differs from the guide

- **Packages.** The guide says to install `virt-manager`. On Arch that brings
  libvirt but no emulator. This package depends on what the guide's virtual
  machine needs: `qemu-desktop` (QEMU with its SPICE and display parts; it
  brings the UEFI firmware `edk2-ovmf`), `swtpm` (TPM 2.0) and `dnsmasq` (the `default`
  network), plus `virtio-win` for the driver ISO.
- **Services.** The guide does not mention that the libvirt daemon has to be
  enabled, nor that the `default` network has to be started and set to start
  automatically. On Arch neither happens by itself.
- **Firewall.** With `ufw` active, a virtual machine on the `default` network
  gets no IP address: libvirt keeps its rules in an nftables table of its own,
  and ufw still drops the DHCP and DNS requests the machine sends to the host.
  The script offers to set `firewall_backend = "iptables"` in
  `/etc/libvirt/network.conf`, which puts libvirt's rules in front of ufw's.
  If you would rather keep libvirt as it is: `ufw allow in on virbr0`, and if
  Windows then has no internet, `ufw route allow in on virbr0` and
  `ufw route allow out on virbr0` as well. (Giving Windows a fixed address and
  public DNS servers by hand also works, but not for an unattended install.)
- **CPU topology.** The virtual CPUs are presented as one socket with several
  cores. libvirt's default is one socket per CPU, and Windows 11 Pro uses at
  most two sockets, so a machine with more than two CPUs would waste them.
- **Memory (step 13).** All of the memory is allocated. Setting "current
  allocation" to 1024 MiB as the guide suggests leaves Windows with 1 GiB once
  the balloon driver is installed, because nothing on the host grows the
  balloon again. Change it in virt-manager if you manage the balloon yourself.
- **Hyper-V enlightenments (step 11).** Those of the guide, plus `runtime` and
  `avic`, which virt-manager 5 adds to every new Windows machine.
- **Video card.** VirtIO instead of the guide's QXL. WinApps itself does not
  use the video card (Remote Desktop has its own display), so this only
  matters when you work in the virt-manager window. Tested on Windows 11 with
  virtio-win 0.1.285: QXL gets a driver from 2020 and stops at 2560x1440;
  VirtIO gets a current driver and reaches 4K. The VirtIO card only follows
  the size of the window ("Resize guest with window") with its helper, the
  VioGpu Resolution Service, which the guest tools do not install; this
  package installs it. It works once a user is logged in, not on the login
  screen.
- **Secure Boot.** The firmware has Secure Boot, as Windows 11 requires, but
  Arch's `edk2-ovmf` comes without enrolled keys, so it is not enforcing.
- **Network during installation.** The guide suggests a temporary `e1000e`
  card for those who want a Microsoft account. Not needed here: the local
  account comes from the answer file and the network card is VirtIO throughout.
- **Password.** The password of the Windows account is set to never expire.
  An account made by an answer file would otherwise expire after 42 days, and
  an expired password cannot log in over Remote Desktop.
- **Time zone.** Windows is set to the host's time zone (the guide has you
  pick your region in Windows Setup).
- **Installation media.** They are removed from the machine at the end, so it
  still starts after you delete the ISO.

Not automated, because the guide marks them optional and they are easy to add
afterwards: the fallback shared folder (virtiofs), a static IP address, and
the SPICE guest tools (the VirtIO guest tools already install the SPICE agent).
CPU pinning and start at boot are offered.

## Sound

WinApps plays sound over Remote Desktop, which has its own audio device and
does not use the virtual machine's sound card. The machine also has the sound
card of the guide's example (`ich9`, played through SPICE), which gives sound
in the virt-manager window.

## If something goes wrong

- The machine's screen is in virt-manager. What was done inside Windows is
  logged in `C:\Windows\Temp\winapps-libvirt-vm.log`.
- If the script is interrupted while Windows installs, Windows carries on.
  `winapps-libvirt-vm --name NAME --finish` waits for it and does the last step.
- If the machine was never started, an unfinished run removes what it made.
  Otherwise remove the machine in virt-manager (with its storage), or:
  `virsh undefine NAME --nvram --tpm` and `virsh vol-delete --pool default NAME.qcow2`.
- The answer-file ISO (`NAME-unattend.iso` in the storage pool) contains the
  Windows password. It is deleted at the end; delete it yourself after a run
  that did not get that far.
