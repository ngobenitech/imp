
# Microsoft Sentinel KQL Queries

## Failed RDP Logins
```kql
SecurityEvent
| where EventID == 4625
```

## Suspicious PowerShell
```kql
DeviceProcessEvents
| where ProcessCommandLine contains "EncodedCommand"
```

## Impossible Travel Detection
```kql
SigninLogs
| summarize count() by IPAddress, Location
```
