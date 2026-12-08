# Regenerate the outlined Bible launcher artwork. Windows GDI+; no runtime font dependency.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$taskRoot = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$assetDir = Join-Path $taskRoot 'design/app-icon'
$resDir = Join-Path $taskRoot 'app/src/main/res'
New-Item -ItemType Directory -Force $assetDir, "$resDir/drawable", "$resDir/mipmap-anydpi-v26" | Out-Null
$culture = [Globalization.CultureInfo]::InvariantCulture
function Num($n) { ([double]$n).ToString('0.###', $culture) }
$textPath = New-Object Drawing.Drawing2D.GraphicsPath
$font = New-Object Drawing.FontFamily('Georgia')
$textPath.AddString('Bible', $font, [int][Drawing.FontStyle]::Bold, 13, (New-Object Drawing.PointF(36,57)), [Drawing.StringFormat]::GenericDefault)
$pts = $textPath.PathPoints
$types = $textPath.PathTypes
$outline = ''
for ($i=0; $i -lt $pts.Length; $i++) {
    $kind = $types[$i] -band 7
    if ($kind -eq 0) { $outline += 'M' + (Num $pts[$i].X) + ',' + (Num $pts[$i].Y) }
    elseif ($kind -eq 1) { $outline += 'L' + (Num $pts[$i].X) + ',' + (Num $pts[$i].Y) }
    elseif ($kind -eq 3) {
        $outline += 'C' + (Num $pts[$i].X) + ',' + (Num $pts[$i].Y) + ' ' + (Num $pts[$i+1].X) + ',' + (Num $pts[$i+1].Y) + ' ' + (Num $pts[$i+2].X) + ',' + (Num $pts[$i+2].Y)
        $i += 2
    }
    if ($types[$i] -band 128) { $outline += 'Z' }
}
$shapes = @(
    @('#183F35','M28,27Q28,23 32,23L77,23Q81,23 81,27L81,81Q81,85 77,85L32,85Q28,85 28,81Z'),
    @('#F8F2E7','M27,24Q27,21 31,21L74,21Q78,21 78,25L78,80L32,80Q27,80 27,75Z'),
    @('#C6A66C','M27,25Q27,21 32,21L35,21L35,74L31,74Q28,74 27,77Z'),
    @('#D6C8AF','M33,75L78,75L78,81L33,81Q28,81 28,78Q28,75 33,75Z'),
    @('#1F4B3F','M52,32L58,32L58,40L66,40L66,46L58,46L58,54L52,54L52,46L44,46L44,40L52,40Z'),
    @('#1F4B3F',$outline)
)
$svg = '<svg xmlns="http://www.w3.org/2000/svg" width="108" height="108" viewBox="0 0 108 108"><rect width="108" height="108" rx="22" fill="#1F4B3F"/>'
$vector = '<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">'
foreach ($shape in $shapes) {
    $svg += '<path fill="' + $shape[0] + '" d="' + $shape[1] + '"/>'
    $vector += '<path android:fillColor="' + $shape[0] + '" android:pathData="' + $shape[1] + '"/>'
}
[IO.File]::WriteAllText("$assetDir/icon.svg", $svg + '</svg>')
[IO.File]::WriteAllText("$resDir/drawable/ic_launcher_foreground.xml", $vector + '</vector>')
$adaptive = '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"><background android:drawable="@color/launcher_background"/><foreground android:drawable="@drawable/ic_launcher_foreground"/></adaptive-icon>'
[IO.File]::WriteAllText("$resDir/mipmap-anydpi-v26/ic_launcher.xml", $adaptive)
[IO.File]::WriteAllText("$resDir/mipmap-anydpi-v26/ic_launcher_round.xml", $adaptive)
[IO.File]::WriteAllText("$resDir/values/launcher_colors.xml", '<resources><color name="launcher_background">#1F4B3F</color></resources>')
$bitmap = New-Object Drawing.Bitmap(540,540)
$graphics = [Drawing.Graphics]::FromImage($bitmap)
$graphics.SmoothingMode = [Drawing.Drawing2D.SmoothingMode]::AntiAlias
$graphics.Clear([Drawing.ColorTranslator]::FromHtml('#1F4B3F'))
$graphics.ScaleTransform(5,5)
foreach ($shape in $shapes) {
    $path = New-Object Drawing.Drawing2D.GraphicsPath
    $commands = [regex]::Matches($shape[1], '[MLQCZ][^MLQCZ]*')
    $x=0.0; $y=0.0
    foreach ($command in $commands) {
        $verb = $command.Value.Substring(0,1)
        $numbers = @([regex]::Matches($command.Value.Substring(1), '-?\d+(?:\.\d+)?') | ForEach-Object { [single]::Parse($_.Value,$culture) })
        switch ($verb) {
            'M' { $path.StartFigure(); $x=$numbers[0]; $y=$numbers[1] }
            'L' { $path.AddLine([single]$x,[single]$y,$numbers[0],$numbers[1]); $x=$numbers[0]; $y=$numbers[1] }
            'Q' {
                $path.AddBezier([single]$x,[single]$y,[single]($x+2*($numbers[0]-$x)/3),[single]($y+2*($numbers[1]-$y)/3),[single]($numbers[2]+2*($numbers[0]-$numbers[2])/3),[single]($numbers[3]+2*($numbers[1]-$numbers[3])/3),$numbers[2],$numbers[3])
                $x=$numbers[2]; $y=$numbers[3]
            }
            'C' { $path.AddBezier([single]$x,[single]$y,$numbers[0],$numbers[1],$numbers[2],$numbers[3],$numbers[4],$numbers[5]); $x=$numbers[4]; $y=$numbers[5] }
            'Z' { $path.CloseFigure() }
        }
    }
    $brush = New-Object Drawing.SolidBrush([Drawing.ColorTranslator]::FromHtml($shape[0]))
    $graphics.FillPath($brush,$path); $brush.Dispose(); $path.Dispose()
}
$bitmap.Save("$assetDir/preview.png", [Drawing.Imaging.ImageFormat]::Png)
$graphics.Dispose(); $bitmap.Dispose(); $textPath.Dispose(); $font.Dispose()
Write-Output 'Generated SVG outlines and adaptive launcher XML. No APK built.'
