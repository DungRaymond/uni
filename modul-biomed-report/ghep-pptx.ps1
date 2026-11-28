param(
    [string]$OutputFile
)

$ScriptPath = Join-Path $PSScriptRoot "pptx_parts.py"
if ($OutputFile) {
    python $ScriptPath merge --output $OutputFile
} else {
    python $ScriptPath merge
}
exit $LASTEXITCODE
