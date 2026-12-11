# game_watch_1210.ps1 -Match <text> [-Log <file>]: every 60 s, the python processes whose command line holds <text> (and their bash parents
# do not matter: the work is in python) run in gaming mode (Idle, mask 255 = 8 of 12 logical processors) while Wow.exe runs, at full power
# (BelowNormal, mask 4095) otherwise (the user's CPU modes; 2026-12-10, the Delegator: "gaming mode if Wow.exe appears").
# Since 2026-12-10 20:35 (the Delegator: the user wrote "IM GAMING" and the game lagged at mask 255) the game-time mode is LOW POWER
# (Idle, mask 3 = 2 logical processors); -GameMask 255 restores gaming mode.
# Ends by itself when no matching process is left. One process, no tail or grep children (windows-monitor-orphans).
param([string]$Match = 'stat_weights', [string]$Log = '', [int]$GameMask = 3)
$last = ''
while ($true) {
    $all = @(Get-CimInstance Win32_Process -Filter "Name = 'python.exe'")
    $procs = @($all | Where-Object { $_.CommandLine -like "*$Match*" })
    # the whole tree: picks and their pool workers too (2026-12-10: only the top process had been set; children took its mode at spawn)
    $ids = @{}; foreach ($c in $procs) { $ids[$c.ProcessId] = $c }
    do { $n = $ids.Count; foreach ($c in $all) { if ($ids.ContainsKey($c.ParentProcessId) -and -not $ids.ContainsKey($c.ProcessId)) { $ids[$c.ProcessId] = $c } } } while ($ids.Count -gt $n)
    if ($procs) { $procs = @($ids.Values) }
    if (-not $procs) { if ($Log) { Add-Content $Log "game_watch: $(Get-Date -Format 'yyyy-MM-dd_HH:mm') no process left, ending" }; break }
    $game = [bool](Get-Process Wow -ErrorAction SilentlyContinue)
    if ($game) { $mode = $(if ($GameMask -eq 255) { 'gaming' } else { 'low power' }); $mask = [IntPtr]$GameMask; $prio = 'Idle' } else { $mode = 'full'; $mask = [IntPtr]4095; $prio = 'BelowNormal' }
    foreach ($c in $procs) {
        try { $p = Get-Process -Id $c.ProcessId -ErrorAction Stop; $p.ProcessorAffinity = $mask; $p.PriorityClass = $prio } catch {}
    }
    if ($mode -ne $last -and $Log) { Add-Content $Log "game_watch: $(Get-Date -Format 'yyyy-MM-dd_HH:mm') $mode mode ($($procs.Count) processes)" }
    $last = $mode
    Start-Sleep -Seconds 60
}
