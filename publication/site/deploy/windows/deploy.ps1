param(
  [string]$ArchivePath='C:\Users\a25347\sgk-static-deploy.zip',
  [string]$SitePath='D:\sgk'
)
$ErrorActionPreference='Stop'
Import-Module WebAdministration
$root=$SitePath;$incoming=$ArchivePath;$stamp=[DateTime]::UtcNow.ToString('yyyyMMddHHmmss');$backup='D:\sgk-deployment-backup-'+$stamp
& cmd.exe /c 'pm2 delete sgk >nul 2>&1'
& cmd.exe /c 'pm2 delete sgk-feedback >nul 2>&1'
New-Item -ItemType Directory -Path $backup -Force|Out-Null
foreach($name in '_next','downloads','learn','read','search','start','suggestions','index.html','favicon.svg','_headers','.assetsignore','web.config','ecosystem.config.cjs','feedback-server.cjs'){if(Test-Path(Join-Path $root $name)){Move-Item(Join-Path $root $name)$backup}}
New-Item -ItemType Directory -Path $root,(Join-Path $root 'data') -Force|Out-Null
Expand-Archive -Path $incoming -DestinationPath $root -Force
if(-not(Test-Path IIS:\AppPools\sgk)){New-WebAppPool -Name sgk|Out-Null}
Set-ItemProperty IIS:\AppPools\sgk -Name managedRuntimeVersion -Value ''
if(-not(Get-WebApplication -Site 'Default Web Site' -Name SGK -ErrorAction SilentlyContinue)){New-WebApplication -Site 'Default Web Site' -Name SGK -PhysicalPath $root -ApplicationPool sgk|Out-Null}else{Set-ItemProperty 'IIS:\Sites\Default Web Site\SGK' -Name physicalPath -Value $root}
$location='Default Web Site/SGK'
Set-WebConfigurationProperty -PSPath 'MACHINE/WEBROOT/APPHOST' -Location $location -Filter 'system.webServer/security/authentication/anonymousAuthentication' -Name enabled -Value true
Set-WebConfigurationProperty -PSPath 'MACHINE/WEBROOT/APPHOST' -Location $location -Filter 'system.webServer/security/authentication/windowsAuthentication' -Name enabled -Value false
Clear-WebConfiguration -PSPath 'MACHINE/WEBROOT/APPHOST' -Location $location -Filter 'system.webServer/security/authorization'
Add-WebConfiguration -PSPath 'MACHINE/WEBROOT/APPHOST' -Location $location -Filter 'system.webServer/security/authorization' -Value @{accessType='Allow';users='*'}
$allowed=Get-WebConfiguration -PSPath 'MACHINE/WEBROOT/APPHOST' -Filter 'system.webServer/rewrite/allowedServerVariables'
foreach($name in 'HTTP_OAI_AUTHENTICATED_USER_ID','HTTP_X_SGK_ORIGINAL_HOST'){if(-not($allowed.Collection|Where-Object{$_.name -eq $name})){Add-WebConfigurationProperty -PSPath 'MACHINE/WEBROOT/APPHOST' -Filter 'system.webServer/rewrite/allowedServerVariables' -Name '.' -Value @{name=$name}}}
Push-Location $root;& pm2 start '.\ecosystem.config.cjs';if($LASTEXITCODE-ne 0){throw 'PM2 start failed'};& pm2 save;Pop-Location
Start-Sleep -Seconds 3
$feedback=Invoke-WebRequest -UseBasicParsing 'http://127.0.0.1:5189/api/suggestions' -Headers @{'oai-authenticated-user-id'='COA\a25347'}
[pscustomobject]@{FeedbackStatus=$feedback.StatusCode;IisPath=(Get-WebApplication -Site 'Default Web Site' -Name SGK).Path;PhysicalPath=$root;Backup=$backup;Files=(Get-ChildItem $root -Recurse -File).Count}
