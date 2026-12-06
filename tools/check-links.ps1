# Checks every local href/src on all HTML pages (DE root + en/) and reports broken ones.
# Usage: powershell -File tools\check-links.ps1      Exit code 1 if anything is broken.
$site = Split-Path -Parent $PSScriptRoot
$pages = Get-ChildItem $site -Recurse -Filter *.html | Where-Object { $_.FullName -notlike '*\tools\*' }
$bad = @(); $n = 0
foreach ($f in $pages) {
  $h = [IO.File]::ReadAllText($f.FullName)
  foreach ($m in [regex]::Matches($h, '(?:href|src)="([^"#:?]+)(#[^"]*)?"')) {
    $n++
    if (-not (Test-Path (Join-Path $f.DirectoryName $m.Groups[1].Value))) {
      $bad += "$($f.FullName.Substring($site.Length + 1)) -> $($m.Groups[1].Value)"
    }
  }
}
# CSS url(...) references
$css = Join-Path $site 'style.css'
foreach ($m in [regex]::Matches([IO.File]::ReadAllText($css), 'url\("([^"]+)"\)')) {
  $n++
  if (-not (Test-Path (Join-Path $site $m.Groups[1].Value))) { $bad += "style.css -> $($m.Groups[1].Value)" }
}
# Every DE page needs its EN counterpart via the language switch, and vice versa
foreach ($f in $pages) {
  $h = [IO.File]::ReadAllText($f.FullName)
  if ($h -notmatch 'class="lang-switch"') { $bad += "$($f.Name): no language switch" }
}
"Checked $n links/images on $($pages.Count) pages."
if ($bad.Count) { "BROKEN ($($bad.Count)):"; $bad; exit 1 } else { "All OK." }
