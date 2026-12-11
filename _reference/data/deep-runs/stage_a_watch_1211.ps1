# The game watcher beside stage_a_1211.sh (2026-12-11): game_watch_1210.ps1 over every python process of the lane, started again between
# steps while the lane's running marker stands.
$d = 'F:\wow-forever\_reference\data\deep-runs'
while (Test-Path "$d\r1211\sa\running") {
    & "$d\r1210\game_watch_1210.ps1" -Match '_reference' -Log "$d\r1211\stage-a-watch.log"
    Start-Sleep -Seconds 15
}
