# Closes any existing "Local LLM" app tab in any browser (best effort).
# run.bat calls this just before opening a fresh tab, so launches do not
# pile up duplicate app tabs. Any failure simply leaves the tab alone.
# Fast passes cover the Chromium family (Chrome, Edge, Brave, Opera,
# Vivaldi, Arc - one shared window class) and the Mozilla family
# (Firefox, Zen, LibreWolf, Tor - another). A final generic pass scans
# every other window for a tab with our title, which reaches browsers
# like DuckDuckGo that use neither class.
try {
  Add-Type -AssemblyName UIAutomationClient
  $AE = [System.Windows.Automation.AutomationElement]
  $TS = [System.Windows.Automation.TreeScope]
  $tabCond = New-Object System.Windows.Automation.PropertyCondition($AE::ControlTypeProperty, [System.Windows.Automation.ControlType]::TabItem)
  $btnCond = New-Object System.Windows.Automation.PropertyCondition($AE::ControlTypeProperty, [System.Windows.Automation.ControlType]::Button)

  function Close-InWindow($win) {
    $closed = $false
    try {
      $tabs = $win.FindAll($TS::Descendants, $tabCond)
      foreach ($tab in $tabs) {
        if ($tab.Current.Name -like 'Local LLM*') {
          $btns = $tab.FindAll($TS::Descendants, $btnCond)
          foreach ($b in $btns) {
            try { $b.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke(); $closed = $true } catch {}
          }
        }
      }
    } catch {}
    return $closed
  }

  function Windows-ByClass([string]$className) {
    $cond = New-Object System.Windows.Automation.PropertyCondition($AE::ClassNameProperty, $className)
    return $AE::RootElement.FindAll($TS::Children, $cond)
  }

  # Fast passes, with retries while a browser's tab tree warms up.
  $done = $false
  for ($attempt = 0; $attempt -lt 3 -and -not $done; $attempt++) {
    $sawAny = $false
    foreach ($cls in @('Chrome_WidgetWin_1', 'MozillaWindowClass')) {
      foreach ($win in (Windows-ByClass $cls)) {
        $sawAny = $true
        if (Close-InWindow $win) { $done = $true }
      }
    }
    if (-not $sawAny) { break }
    if (-not $done) { Start-Sleep -Milliseconds 400 }
  }

  # Generic pass: every remaining top-level window, one sweep.
  $all = $AE::RootElement.FindAll($TS::Children, [System.Windows.Automation.Condition]::TrueCondition)
  foreach ($win in $all) {
    try {
      if ($win.Current.ClassName -in @('Chrome_WidgetWin_1', 'MozillaWindowClass')) { continue }
      Close-InWindow $win | Out-Null
    } catch {}
  }
} catch {}
