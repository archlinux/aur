# Builds the external (MAML) help of a module from its markdown documentation with platyPS 0.x from
# powershell-platyps, like the BuildDocs task of the module's tools/InvokeBuild.ps1 does
param(
    # The folder with the markdown files of a culture, e.g. docs/en-US
    [Parameter(Mandatory)] [string] $DocsPath,
    # The folder to write the help to, e.g. en-US of the module
    [Parameter(Mandatory)] [string] $OutputPath
)

Set-StrictMode -Version 3.0
$ErrorActionPreference = 'Stop'

Import-Module -Name platyPS -MaximumVersion 0.99
$null = New-ExternalHelp -Path $DocsPath -OutputPath $OutputPath -Force
