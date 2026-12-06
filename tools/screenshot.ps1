# Full-page screenshot of one page with headless Microsoft Edge.
# Usage: powershell -File tools\screenshot.ps1 -Page index.html [-Out C:\path\shot.png] [-Width 1280] [-Height 3000] [-WaitMs 4000]
#   -Page   path relative to the site root, e.g. en/service.html
#   -Width  390 gives a phone view (rendered inside an iframe, because Edge has a minimum window width)
param(
  [Parameter(Mandatory)] [string]$Page,
  [string]$Out = (Join-Path $env:TEMP 'das-shot.png'),
  [int]$Width = 1280,
  [int]$Height = 3000,
  [int]$WaitMs = 4000
)
$site = Split-Path -Parent $PSScriptRoot
$edge = @("${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe", "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe") |
  Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $edge) { throw 'Microsoft Edge not found.' }
$file = Join-Path $site $Page
if (-not (Test-Path $file)) { throw "Page not found: $file" }
$url = ([Uri]$file).AbsoluteUri
$profile = Join-Path $env:TEMP 'das-edge-profile'
if ($Width -lt 500) {
  $probe = Join-Path $env:TEMP 'das-phone-probe.html'
  "<html><body style='margin:0'><iframe src='$url' style='width:${Width}px;height:${Height}px;border:0'></iframe></body></html>" |
    Out-File -Encoding utf8 $probe
  & $edge --headless=new --disable-gpu --hide-scrollbars --user-data-dir="$profile" --allow-file-access-from-files `
    --virtual-time-budget=$WaitMs --window-size="600,$Height" --screenshot="$Out" ([Uri]$probe).AbsoluteUri 2>$null | Out-Null
} else {
  & $edge --headless=new --disable-gpu --hide-scrollbars --user-data-dir="$profile" `
    --virtual-time-budget=$WaitMs --window-size="$Width,$Height" --screenshot="$Out" $url 2>$null | Out-Null
}
if (Test-Path $Out) { "Saved: $Out" } else { throw 'Screenshot failed.' }
