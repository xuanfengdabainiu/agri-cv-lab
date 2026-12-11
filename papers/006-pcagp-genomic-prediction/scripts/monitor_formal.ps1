param(
    [string]$RunDir = 'D:\science-data\runs\pcagp\formal-002-5fold-e200',
    [int]$IntervalSeconds = 30
)

$progress = Join-Path $RunDir 'progress.csv'
$metrics = Join-Path $RunDir 'metrics.csv'

while ($true) {
    $proc = Get-Process -Name python -ErrorAction SilentlyContinue
    if (Test-Path $progress) {
        $last = Import-Csv $progress | Select-Object -Last 1
        if ($last) {
            Write-Output ("{0} fold={1} epoch={2} PCC={3} MSE={4}" -f (Get-Date), $last.fold, $last.epoch, $last.pcc, $last.mse)
        }
    } else {
        Write-Output ("{0} waiting for progress.csv" -f (Get-Date))
    }
    if (Test-Path $metrics) {
        Write-Output 'TRAINING_COMPLETE'
        break
    }
    if (-not $proc) {
        Write-Output 'TRAINING_PROCESS_NOT_FOUND'
        break
    }
    Start-Sleep -Seconds $IntervalSeconds
}
