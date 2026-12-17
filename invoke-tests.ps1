# Runs the Pester tests of the module like its tools/PesterTest.ps1 does, with Pester from
# powershell-pester. They import the module the build assembled in output/.
param(
    # The tests folder of the module's repository
    [Parameter(Mandatory)] [string] $Path
)

Set-StrictMode -Version 3.0
$ErrorActionPreference = 'Stop'

Import-Module -Name Pester -MinimumVersion 5.0
$configuration = [PesterConfiguration]::Default
$configuration.Output.Verbosity = 'Detailed'
$configuration.Run.Path = $Path
$configuration.Run.Throw = $true
Invoke-Pester -Configuration $configuration -WarningAction Ignore
