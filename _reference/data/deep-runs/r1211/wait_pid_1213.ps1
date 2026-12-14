# wait_pid_1213.ps1 -ProcId <pid> (2026-12-13, the rejoin after the reap of 2026-12-12 16:59): wait for a process this shell did not start
# and print its exit code. The handle is taken while the process still runs (it is suspended when this starts), so ExitCode is readable.
param([int]$ProcId)
try { $p = Get-Process -Id $ProcId -ErrorAction Stop } catch { Write-Output "gone"; exit 2 }
$null = $p.Handle
$p.WaitForExit()
Write-Output $p.ExitCode
