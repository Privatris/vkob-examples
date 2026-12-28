# Mask a file. Run: ./redact_file.ps1 -Path report.docx -Output masked.docx
param([Parameter(Mandatory)][string]$Path, [Parameter(Mandatory)][string]$Output)
$ErrorActionPreference = "Stop"
if (-not $env:VKOB_KEY) { throw "Set VKOB_KEY first. Get a key at https://portal.vkob.com" }
$url = if ($env:VKOB_URL) { $env:VKOB_URL } else { "https://portal.vkob.com" }

# PDF, Office files and pictures are recognised from their content. These need their type.
$types = @{ ".csv" = "text/csv"; ".json" = "application/json"; ".xml" = "application/xml"; ".html" = "text/html"; ".eml" = "message/rfc822" }
$type = $types[[IO.Path]::GetExtension($Path).ToLower()]
if (-not $type) { $type = "application/octet-stream" }

Invoke-WebRequest -Method Post -Uri "$url/v1/file/redact" -InFile $Path -OutFile $Output `
    -ContentType $type -Headers @{ Authorization = "Bearer $env:VKOB_KEY" } -UseBasicParsing
Write-Output "Written: $Output"
