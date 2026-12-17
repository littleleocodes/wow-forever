# game_watch_1214.ps1 (re-pin step 3; the Delegator, 2026-12-14: the user said "gaming mode", the game open): every 60 s, while the
# step-3 lane (rp3_lane_1214.sh) or the swap-race waiter (rp3_ench_swap_wait_1214.sh) runs, every project process (python and the
# bench under F:\wow-forever, the lane's bash) runs in LOW POWER (Idle, mask 3) while Wow.exe runs, and at full power (BelowNormal,
# mask 4095) otherwise. Unlike game_watch_1210.ps1 it ends when the lane's bash is gone, not when no python is running (a step boundary
# has none for a moment), and it reaches the bench (foreverbench), not only python. One process, no tail or grep children.
#   powershell -NoProfile -ExecutionPolicy Bypass -File _reference/data/deep-runs/r1211/game_watch_1214.ps1
param([int]$GameMask = 3, [string]$Match = 'rp3_lane_1214|rp3_ench_swap_wait_1214')   # -Match: the lane's bash (step 4: 'rp4_lane_1214')
$log = 'F:\wow-forever\_reference\data\deep-runs\r1211\game-watch-1214.log'
$last = ''
# (2026-12-14 22:2x) started before the lane, as the Delegator orders the relaunch: wait up to 5 minutes for the lane's bash
for ($t = 0; $t -lt 300; $t += 5) {
    if (Get-CimInstance Win32_Process -Filter "Name = 'bash.exe'" | Where-Object { ([string]$_.CommandLine) -match $Match }) { break }
    Start-Sleep -Seconds 5
}
while ($true) {
    $all = @(Get-CimInstance Win32_Process)
    $roots = @($all | Where-Object { $_.Name -eq 'bash.exe' -and ([string]$_.CommandLine) -match $Match })
    if (-not $roots) { Add-Content $log "game_watch: $(Get-Date -Format 'yyyy-MM-dd_HH:mm') the lane's bash is gone, ending"; break }
    $ids = @{}; foreach ($c in $roots) { $ids[$c.ProcessId] = $c }
    do { $n = $ids.Count; foreach ($c in $all) { if ($ids.ContainsKey($c.ParentProcessId) -and -not $ids.ContainsKey($c.ProcessId)) { $ids[$c.ProcessId] = $c } } } while ($ids.Count -gt $n)
    $procs = @($ids.Values)
    $game = [bool](Get-Process Wow -ErrorAction SilentlyContinue)
    if ($game) { $mode = $(if ($GameMask -eq 255) { 'gaming' } else { 'low power' }); $mask = [IntPtr]$GameMask; $prio = 'Idle' } else { $mode = 'full'; $mask = [IntPtr]4095; $prio = 'BelowNormal' }
    foreach ($c in $procs) {
        try { $p = Get-Process -Id $c.ProcessId -ErrorAction Stop; $p.ProcessorAffinity = $mask; $p.PriorityClass = $prio } catch {}
    }
    if ($mode -ne $last) { Add-Content $log "game_watch: $(Get-Date -Format 'yyyy-MM-dd_HH:mm') $mode mode ($($procs.Count) processes)" }
    $last = $mode
    Start-Sleep -Seconds 60
}
