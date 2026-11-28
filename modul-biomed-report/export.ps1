param(
    [string]$Only,
    [switch]$HtmlOnly,
    [string]$LibreOffice
)

$ErrorActionPreference = "Stop"
$options = @()
if ($Only) { $options += @("--only", $Only) }
if ($HtmlOnly) { $options += "--html-only" }
if ($LibreOffice) { $options += @("--libreoffice", $LibreOffice) }

python (Join-Path $PSScriptRoot "export.py") @options
if ($LASTEXITCODE -ne 0) { throw "Export failed (exit $LASTEXITCODE)." }
