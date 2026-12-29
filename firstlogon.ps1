# Runs once, elevated, at the first logon of the Windows account that
# winapps-libvirt-vm created. It performs the "Final Configuration Steps" of
# the WinApps libvirt guide and then shuts Windows down, which is how the
# script on the Linux side knows that the installation has finished.
#
# Log: C:\Windows\Temp\winapps-libvirt-vm.log

$ErrorActionPreference = 'Continue'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
Start-Transcript -Path "$env:SystemRoot\Temp\winapps-libvirt-vm.log" -Append | Out-Null

function Step($text) { Write-Host "`n=== $text" }

Step 'VirtIO drivers and QEMU Guest Agent (virtio-win-guest-tools.exe)'
$tools = Get-PSDrive -PSProvider FileSystem |
    ForEach-Object { Join-Path $_.Root 'virtio-win-guest-tools.exe' } |
    Where-Object { Test-Path -LiteralPath $_ } |
    Select-Object -First 1
if ($tools) {
    $p = Start-Process -FilePath $tools -ArgumentList '/install', '/passive', '/norestart' -Wait -PassThru
    Write-Host "$tools exited with code $($p.ExitCode) (0 = done, 3010 = done, restart needed)"
} else {
    Write-Host 'ERROR: virtio-win-guest-tools.exe was not found on any drive.'
}
Get-Service -Name 'QEMU-GA' -ErrorAction SilentlyContinue | Format-Table -AutoSize | Out-String | Write-Host

# Not in the guide, which uses a QXL video card. For the VirtIO video card the
# guest tools install the driver but not its helper, without which the Windows
# desktop does not follow the size of the virt-manager window.
Step 'Resize helper for the VirtIO video card (VioGpu Resolution Service)'
$helper = Get-PSDrive -PSProvider FileSystem |
    ForEach-Object { Join-Path $_.Root 'viogpudo\w11\amd64' } |
    Where-Object { Test-Path -LiteralPath (Join-Path $_ 'vgpusrv.exe') } |
    Select-Object -First 1
if ($helper) {
    $target = Join-Path $env:ProgramFiles 'Virtio-Win\Viogpudo'
    New-Item -ItemType Directory -Path $target -Force | Out-Null
    Copy-Item -LiteralPath (Join-Path $helper 'vgpusrv.exe'), (Join-Path $helper 'viogpuap.exe') -Destination $target -Force
    & (Join-Path $target 'vgpusrv.exe') -i 2>&1 | Out-String | Write-Host
} else {
    Write-Host 'vgpusrv.exe was not found on the driver ISO; the desktop will not resize with the window.'
}

Step 'WinApps registry settings and scheduled tasks (install.bat)'
$bat = Join-Path $here 'oem\install.bat'
if (Test-Path -LiteralPath $bat) {
    # (install.bat itself prints "Failed to create scheduled task TimeSync" right
    # after schtasks reports success; that message is wrong, the task exists.)
    & cmd.exe /c "`"$bat`" 2>&1" | Out-String | Write-Host
} else {
    Write-Host "ERROR: $bat not found."
}

# Not in the guide. Unlike an account made by hand during Windows setup, one
# made by an answer file has a password that expires (after 42 days), and an
# expired password cannot be used over Remote Desktop.
Step 'Password of this account never expires'
Write-Host "Expiry date before: $((Get-LocalUser -Name $env:USERNAME).PasswordExpires)"
try {
    Set-LocalUser -Name $env:USERNAME -PasswordNeverExpires $true -ErrorAction Stop
    Write-Host "Set for '$env:USERNAME'."
} catch {
    Write-Host "Set-LocalUser failed ($_); using 'net accounts' instead."
    & net.exe accounts /maxpwage:unlimited | Out-String | Write-Host
}

# Not in the guide either, where you pick your region by hand. The virtual
# machine's clock is the host's local time, so Windows has to be in the same
# time zone as the host or its clock is wrong. Windows' own ICU library
# translates the host's zone name (such as Europe/Berlin).
Step 'Time zone of the host'
$zoneFile = Join-Path $here 'timezone.txt'
if (Test-Path -LiteralPath $zoneFile) {
    $iana = (Get-Content -LiteralPath $zoneFile -TotalCount 1).Trim()
    try {
        Add-Type -Namespace WinAppsVm -Name Icu -MemberDefinition @'
[DllImport("icu.dll", CharSet = CharSet.Unicode, CallingConvention = CallingConvention.Cdecl)]
public static extern int ucal_getWindowsTimeZoneID(string id, int len, System.Text.StringBuilder winid, int winidCapacity, ref int status);
'@
        $name = New-Object System.Text.StringBuilder 128
        $status = 0
        $length = [WinAppsVm.Icu]::ucal_getWindowsTimeZoneID($iana, -1, $name, $name.Capacity, [ref]$status)
        if ($status -le 0 -and $length -gt 0) {
            & tzutil.exe /s $name.ToString()
            Write-Host "$iana -> $($name.ToString()) (tzutil exit code $LASTEXITCODE)"
        } else {
            Write-Host "No Windows time zone found for '$iana' (ICU status $status). Set it by hand in Settings."
        }
    } catch {
        Write-Host "Could not set the time zone ($_). Set it by hand in Settings."
    }
} else {
    Write-Host 'No timezone.txt; leaving the time zone alone.'
}

Step 'Done; shutting down'
Stop-Transcript | Out-Null
& shutdown.exe /s /t 15 /c "WinApps virtual machine setup is complete. Windows will now shut down."
