<#
.SYNOPSIS
    Converts all SVGs from figures/diagrams/svg/ to PDF in figures/diagrams/
    using Inkscape.

.DESCRIPTION
    Locates the repository root (one level above this script) and processes
    every .svg file under figures/diagrams/svg/. Each SVG is exported as a
    PDF into figures/diagrams/ with the same base name.
    
    A PDF is regenerated only if it does not exist yet or if the source SVG
    has been modified more recently.
    
    The script can be invoked from any location; it automatically resolves
    paths relative to the script's parent directory (the repo root).

.PARAMETER None
    This script takes no parameters.

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File scripts\convert_svg_to_pdf.ps1

.NOTES
    Requirements:
      - Inkscape must be installed and available in the PATH.
      - Verify installation with: inkscape --version
#>

# Determine the repository root (one step back from this script's location)
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepoRoot  = Resolve-Path (Join-Path $ScriptDir "..")

# Paths relative to repo root
$svgDir = Join-Path $RepoRoot "figures" "diagrams" "svg"
$pdfDir = Join-Path $RepoRoot "figures" "diagrams"

# Ensure Inkscape is available
if (-not (Get-Command "inkscape" -ErrorAction SilentlyContinue)) {
    Write-Error "Inkscape is not found in PATH. Please install Inkscape and try again."
    exit 1
}

# Validate SVG source directory
if (-not (Test-Path $svgDir -PathType Container)) {
    Write-Warning "SVG directory not found: $svgDir"
    exit 0
}

# Create PDF output directory if missing
if (-not (Test-Path $pdfDir -PathType Container)) {
    New-Item -ItemType Directory -Path $pdfDir -Force | Out-Null
}

$svgFiles = Get-ChildItem -Path $svgDir -Filter "*.svg"
if ($svgFiles.Count -eq 0) {
    Write-Host "No .svg files found in $svgDir"
    exit 0
}

$converted   = 0
$skipped     = 0
$failed      = 0

foreach ($svg in $svgFiles) {
    $pdfPath = Join-Path $pdfDir "$($svg.BaseName).pdf"
    $needsConversion = $true

    if (Test-Path $pdfPath) {
        $pdfLastWrite = (Get-Item $pdfPath).LastWriteTime
        $svgLastWrite = $svg.LastWriteTime
        if ($pdfLastWrite -ge $svgLastWrite) {
            $needsConversion = $false
            $skipped++
        }
    }

    if ($needsConversion) {
        Write-Host "Converting: $($svg.Name) -> $($svg.BaseName).pdf"
        $arguments = @(
            "--export-filename=$pdfPath",
            $svg.FullName
        )
        & inkscape $arguments 2>&1 | Out-Null

        if ($LASTEXITCODE -eq 0) {
            Write-Host "  OK" -ForegroundColor Green
            $converted++
        } else {
            Write-Host "  ERROR (exit code $LASTEXITCODE)" -ForegroundColor Red
            $failed++
        }
    }
}

Write-Host ""
Write-Host "Summary: $converted converted, $skipped skipped, $failed failed"