# mem_floor_1214.ps1 (re-pin step 3; the Delegator, 2026-12-14: "gaming mode", memory floor 6/8 GB while gaming): mem_floor_1211.ps1
# for the step-3 lane: while rp3_lane_1214.sh or rp3_ench_swap_wait_1214.sh runs, read free physical memory once a minute; under
# -Low GB free, suspend the lane's processes (NtSuspendProcess, not stop: python and the bench under F:\wow-forever, the lane's bash);
# resume them above -High GB. The floor follows the game (the Delegator, 2026-12-14 22:21): -Low/-High (3/5) while Wow.exe is closed,
# -GameLow/-GameHigh (6/8) while it runs, read each minute. Log r1211/mem-floor-1214.log.
#   powershell -NoProfile -ExecutionPolicy Bypass -File _reference/data/deep-runs/r1211/mem_floor_1214.ps1
param([double]$Low = 3.0, [double]$High = 5.0, [double]$GameLow = 6.0, [double]$GameHigh = 8.0)
$BaseLow = $Low; $BaseHigh = $High; $lastFloor = ''
Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
public static class NtMemFloor {
  [DllImport("ntdll.dll")] public static extern int NtSuspendProcess(IntPtr h);
  [DllImport("ntdll.dll")] public static extern int NtResumeProcess(IntPtr h);
}
"@
$d = 'F:\wow-forever\_reference\data\deep-runs\r1211'
$log = "$d\mem-floor-1214.log"
function Say($t) { Add-Content -Path $log -Value "$(Get-Date -Format 'yyyy-MM-dd HH:mm') $t" }
function Lane {
    Get-CimInstance Win32_Process | Where-Object {
        $c = [string]$_.CommandLine
        ($_.Name -match '^(python|foreverbench)' -and $c -match '_reference|foreverbench') -or ($_.Name -eq 'bash.exe' -and $c -match 'rp3_lane_1214|rp3_ench_swap_wait_1214')
    }
}
$suspended = @()
$n = 0
Say "start: floor $BaseLow/$BaseHigh GB with the game closed, $GameLow/$GameHigh GB while it runs"
function LaneUp { [bool](Get-CimInstance Win32_Process -Filter "Name = 'bash.exe'" | Where-Object { ([string]$_.CommandLine) -match 'rp3_lane_1214|rp3_ench_swap_wait_1214' }) }
# (2026-12-14 22:2x) started before the lane, as the Delegator orders the relaunch: wait up to 5 minutes for the lane's bash
for ($t = 0; $t -lt 300; $t += 5) {
    if (Get-CimInstance Win32_Process -Filter "Name = 'bash.exe'" | Where-Object { ([string]$_.CommandLine) -match 'rp3_lane_1214|rp3_ench_swap_wait_1214' }) { break }
    Start-Sleep -Seconds 5
}
while (LaneUp) {
    $free = [math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1MB, 2)
    if (Get-Process Wow -ErrorAction SilentlyContinue) { $Low = $GameLow; $High = $GameHigh } else { $Low = $BaseLow; $High = $BaseHigh }
    if ("$Low/$High" -ne $lastFloor) { Say "floor $Low GB, resume above $High GB"; $lastFloor = "$Low/$High" }
    if ($suspended.Count -eq 0 -and $free -lt $Low) {
        foreach ($w in Lane) {
            try { $p = Get-Process -Id $w.ProcessId -ErrorAction Stop; [void][NtMemFloor]::NtSuspendProcess($p.Handle); $suspended += $w.ProcessId } catch {}
        }
        Say "SUSPENDED $($suspended.Count) lane processes at $free GB free ($($suspended -join ','))"
    } elseif ($suspended.Count -gt 0 -and $free -gt $High) {
        foreach ($procId in $suspended) {
            try { $p = Get-Process -Id $procId -ErrorAction Stop; [void][NtMemFloor]::NtResumeProcess($p.Handle) } catch {}
        }
        Say "RESUMED $($suspended.Count) lane processes at $free GB free"
        $suspended = @()
    } elseif ($n % 10 -eq 0) {
        $mb = (Lane | Measure-Object -Property WorkingSetSize -Sum).Sum / 1MB
        Say "free $free GB; lane $([int]$mb) MB$(if ($suspended.Count) { ' (suspended)' })"
    }
    $n++
    Start-Sleep -Seconds 60
}
if ($suspended.Count -gt 0) {
    foreach ($procId in $suspended) { try { $p = Get-Process -Id $procId -ErrorAction Stop; [void][NtMemFloor]::NtResumeProcess($p.Handle) } catch {} }
}
Say "end: the lane's bash is gone"
