param(
    [Parameter(Mandatory)][string]$Keystore,
    [Parameter(Mandatory)][string]$KeyAlias,
    [Parameter(Mandatory)][ValidateRange(1,2100000000)][int]$VersionCode,
    [string]$VersionName = '1.0.0'
)
$ErrorActionPreference = 'Stop'
$repository = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$keyPath = (Resolve-Path -LiteralPath $Keystore).Path
if ($keyPath.StartsWith($repository + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Keep the private upload keystore outside the repository.'
}
$runId = Get-Date -Format 'yyyyMMdd-HHmmss'
$destination = Join-Path $repository "artifacts/android/upload/$runId"
if (Test-Path -LiteralPath $destination) { throw 'Output already exists; do not overwrite an earlier candidate.' }
$names = @('BIBLEAPP_UPLOAD_KEYSTORE','BIBLEAPP_UPLOAD_KEY_ALIAS','BIBLEAPP_UPLOAD_STORE_PASSWORD','BIBLEAPP_UPLOAD_KEY_PASSWORD')
$previous = @{}
foreach ($name in $names) { $previous[$name] = [Environment]::GetEnvironmentVariable($name, 'Process') }
function Read-LocalSecret([string]$Prompt) {
    $secure = Read-Host $Prompt -AsSecureString
    $pointer = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure)
    try { [Runtime.InteropServices.Marshal]::PtrToStringBSTR($pointer) }
    finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($pointer); $secure.Dispose() }
}
Push-Location $repository
try {
    $env:BIBLEAPP_UPLOAD_KEYSTORE = $keyPath
    $env:BIBLEAPP_UPLOAD_KEY_ALIAS = $KeyAlias
    $env:BIBLEAPP_UPLOAD_STORE_PASSWORD = Read-LocalSecret 'Keystore password (local prompt only)'
    $env:BIBLEAPP_UPLOAD_KEY_PASSWORD = Read-LocalSecret 'Key password (local prompt only)'
    & './.tooling/gradle-9.1.0/bin/gradle.bat' --offline --no-daemon -g .tooling/gradle-home :app:bundleRelease "-PappVersionName=$VersionName" "-PappVersionCode=$VersionCode" --console=plain
    if ($LASTEXITCODE -ne 0) { throw 'Release build failed; no upload candidate copied.' }
    $bundle = Join-Path $repository 'app/build/outputs/bundle/release/app-release.aab'
    & jarsigner -verify $bundle
    if ($LASTEXITCODE -ne 0) { throw 'Bundle signature verification failed.' }
    # The separate verifier rejects unsigned bundles; jarsigner alone may return zero for unsigned JARs.
    & python scripts/release/verify_upload_bundle.py --bundle $bundle
    if ($LASTEXITCODE -ne 0) { throw 'Bundle inspection failed; no upload candidate copied.' }
    New-Item -ItemType Directory -Path $destination | Out-Null
    $target = Join-Path $destination "NgoiLoi-$VersionName-$VersionCode.aab"
    Copy-Item -LiteralPath $bundle -Destination $target
    Get-FileHash -LiteralPath $target -Algorithm SHA256
    Write-Host 'Local signed candidate only. No upload, publication or content-rights approval was performed.'
}
finally {
    foreach ($name in $names) { [Environment]::SetEnvironmentVariable($name, $previous[$name], 'Process') }
    Pop-Location
}
