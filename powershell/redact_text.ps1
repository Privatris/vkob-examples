# Mask a text. Run: $env:VKOB_KEY = "vkob_..."; ./redact_text.ps1
param([string]$Text = "Hi, Nadia Ferreira here. Call me at 902-555-0147.")
$ErrorActionPreference = "Stop"
if (-not $env:VKOB_KEY) { throw "Set VKOB_KEY first. Get a key at https://portal.vkob.com" }
$url = if ($env:VKOB_URL) { $env:VKOB_URL } else { "https://portal.vkob.com" }

$body = [Text.Encoding]::UTF8.GetBytes((@{ text = $Text } | ConvertTo-Json))
$answer = Invoke-RestMethod -Method Post -Uri "$url/v1/redact" -Body $body `
    -ContentType "application/json" -Headers @{ Authorization = "Bearer $env:VKOB_KEY" }
$answer.text
