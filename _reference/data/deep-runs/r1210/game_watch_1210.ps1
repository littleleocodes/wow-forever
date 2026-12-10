# game_watch_1210.ps1 -Match <text> [-Log <file>]: every 60 s, the python processes whose command line holds <text> (and their bash parents
# do not matter: the work is in python) run in gaming mode (Idle, mask 255 = 8 of 12 logical processors) while Wow.exe runs, at full power
# (BelowNormal, mask 4095) otherwise (the user's CPU modes; 2026-12-10, the Delegator: "gaming mode if Wow.exe appears").
# Ends by itself when no matching process is left. One process, no tail or grep children (windows-monitor-orphans).
param([string]$Match = 'stat_weights', [string]$Log = '')
$last = ''
while ($true) {
    $procs = Get-CimInstance Win32_Process -Filter "Name = 'python.exe'" | Where-Object { $_.CommandLine -like "*$Match*" }
    if (-not $procs) { if ($Log) { Add-Content $Log "game_watch: $(Get-Date -Format 'yyyy-MM-dd_HH:mm') no process left, ending" }; break }
    $game = [bool](Get-Process Wow -ErrorAction SilentlyContinue)
    if ($game) { $mode = 'gaming'; $mask = [IntPtr]255; $prio = 'Idle' } else { $mode = 'full'; $mask = [IntPtr]4095; $prio = 'BelowNormal' }
    foreach ($c in $procs) {
        try { $p = Get-Process -Id $c.ProcessId -ErrorAction Stop; $p.ProcessorAffinity = $mask; $p.PriorityClass = $prio } catch {}
    }
    if ($mode -ne $last -and $Log) { Add-Content $Log "game_watch: $(Get-Date -Format 'yyyy-MM-dd_HH:mm') $mode mode ($($procs.Count) processes)" }
    $last = $mode
    Start-Sleep -Seconds 60
}
