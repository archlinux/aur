# Runs the Rust and Pester tests of DSC with upstream's build helpers
[Diagnostics.CodeAnalysis.SuppressMessageAttribute('PSAvoidGlobalVars', '',
    Justification = 'Test-ProjectWithPester runs Pester from its module, which only sees a global PesterPreference')]
param(
    # The DSC repository, which has to be built already
    [Parameter(Mandatory)] [string] $SourcePath
)

Set-StrictMode -Version 3.0
$ErrorActionPreference = 'Stop'

Set-Location -LiteralPath $SourcePath

# The modules the tests need, from powershell-pester, powershell-yayaml and powershell-pstoml. The
# helpers only install Pester when there's none at all, and Pester 4 from powershell-pester-4, which
# PowerShell's own tests need, is too old for these.
Import-Module -Name Pester -MinimumVersion 5.0
Import-Module -Name Yayaml
Import-Module -Name PSToml

Import-Module ./helpers.build.psm1
$buildData = Import-DscBuildData -RefreshProjects
# Put the built dsc and resources on PATH
Update-PathEnvironment -Release

Test-RustProject -Project $buildData.Projects -Release

# Test-ProjectWithPester only reports failed tests, make them fail the build instead
$global:PesterPreference = New-PesterConfiguration
$global:PesterPreference.Run.Throw = $true
Test-ProjectWithPester -Project $buildData.Projects -Group dsc, adapters, extensions, grammars, resources
