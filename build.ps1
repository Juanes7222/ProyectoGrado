# Compila los diagramas de figures/diagrams/ que cambiaron y luego el
# documento. Los diagramas son documentos standalone: cada .tex produce su
# PDF y el capítulo lo incluye con \includegraphics. Los auxiliares de los
# diagramas van a out_dir/diagrams/ para no ensuciar figures/diagrams/.
#
# Uso:  .\build.ps1

$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $MyInvocation.MyCommand.Path)

$tmp = 'out_dir/diagrams'
New-Item -ItemType Directory -Force -Path $tmp | Out-Null

foreach ($tex in Get-ChildItem 'figures/diagrams/*.tex') {
    $pdf = [IO.Path]::ChangeExtension($tex.FullName, 'pdf')
    if ((Test-Path $pdf) -and (Get-Item $pdf).LastWriteTime -gt $tex.LastWriteTime) {
        continue
    }
    Write-Host "diagrama: $($tex.Name)"
    & pdflatex -interaction=nonstopmode -halt-on-error "-output-directory=$tmp" $tex.FullName |
        Out-Null
    if ($LASTEXITCODE -ne 0) {
        throw "pdflatex falló en $($tex.Name); revisa $tmp/$($tex.BaseName).log"
    }
    Copy-Item "$tmp/$($tex.BaseName).pdf" $pdf -Force
}

& latexmk -pdf -outdir=out_dir main.tex
exit $LASTEXITCODE
