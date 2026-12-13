# Read-only transcription of O5 p. 50. Run on the lab workstation with Security log read access.
Get-WinEvent -FilterHashtable @{
    LogName = 'Security'
    Id = 4624,4625
} -MaxEvents 300 |
ForEach-Object {
    $xml = [xml]$_.ToXml()
    $user = ($xml.Event.EventData.Data |
        Where-Object Name -eq 'TargetUserName').'#text'
    if ($user -in @('hr.test','fin.test','dev.test','it.test')) {
        [PSCustomObject]@{
            Time = $_.TimeCreated
            EventID = $_.Id
            User = $user
            Result = if ($_.Id -eq 4624) { 'Success' } else { 'Failure' }
        }
    }
} | Select-Object -First 15 | Format-Table -AutoSize
