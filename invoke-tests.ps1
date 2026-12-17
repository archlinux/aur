# Runs the Pester tests of platyPS like upstream's CI (appveyor.yml), with Pester 4 from
# powershell-pester-4, which they're written for. They import the module from out/platyPS.
param(
    # The platyPS repository, with the module assembled in out/platyPS
    [Parameter(Mandatory)] [string] $Path
)

Set-Location -LiteralPath $Path
Import-Module -Name Pester -MaximumVersion 4.99 -ErrorAction Stop
Invoke-Pester -Script test/Pester -EnableExit
