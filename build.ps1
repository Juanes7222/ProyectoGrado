# Compila los diagramas de figures/diagrams/ que cambiaron y luego el
# documento. Los diagramas son documentos standalone: cada .tex produce su
# PDF y el capítulo lo incluye con \includegraphics.
#
# La búsqueda es recursiva, de modo que figures/diagrams/modules/ puede
# organizarse en subcarpetas (processor, single_cycle, pipeline, console)
# sin tocar este script. Los auxiliares de cada diagrama van a
# out_dir/diagrams/ conservando la misma estructura de carpetas.
#
# Uso:  .\build.ps1

$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $MyInvocation.MyCommand.Path)
$root = (Get-Location).Path
$diagramsDir = Join-Path $root 'figures\diagrams'

foreach ($tex in Get-ChildItem $diagramsDir -Recurse -Filter '*.tex') {
    # Skip style files
    if ($tex.Name -like 'module_style*') { continue }

    $pdf = [IO.Path]::ChangeExtension($tex.FullName, 'pdf')
    $sourceTime = $tex.LastWriteTime
    if ($tex.FullName.StartsWith((Join-Path $diagramsDir 'modules'))) {
        $styleTime = (Get-Item (Join-Path $diagramsDir 'modules\module_style.tex')).LastWriteTime
        if ($styleTime -gt $sourceTime) { $sourceTime = $styleTime }
    }
    if ((Test-Path $pdf) -and (Get-Item $pdf).LastWriteTime -gt $sourceTime) {
        continue
    }

    # Resolve relative path strictly under figures/diagrams
    $relPath = [IO.Path]::GetRelativePath($diagramsDir, $tex.DirectoryName)
    $tmp = [IO.Path]::GetFullPath((Join-Path $root "out_dir\diagrams\$relPath"))
    New-Item -ItemType Directory -Force -Path $tmp | Out-Null

    $displayRel = [IO.Path]::GetRelativePath($root, $tex.FullName).Replace('\', '/')
    Write-Host "diagrama: $displayRel"

    Push-Location $tex.DirectoryName
    try {
        # Execute pdflatex using fully normalized Windows paths
        & pdflatex -interaction=nonstopmode -halt-on-error "-output-directory=$tmp" $tex.Name | Out-Null
        if ($LASTEXITCODE -ne 0) {
            throw "pdflatex falló en $displayRel; revisa $tmp\$($tex.BaseName).log"
        }
    } finally {
        Pop-Location
    }
    Copy-Item (Join-Path $tmp "$($tex.BaseName).pdf") $pdf -Force
}

& latexmk -pdf -outdir=out_dir main.tex
exit $LASTEXITCODE
