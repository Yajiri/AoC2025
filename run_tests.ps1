$ErrorActionPreference = "Stop"

$image = docker images -q python-env 2>$null

if (-not $image) {
    Write-Host "Building python-env..."
    docker build -t python-env .
}

Write-Host "::group::Check Python formatting"
    docker run --rm `
    -v "${PWD}:/workspace" `
    -w /workspace `
    python-env `
    ruff format --check python/

if ($LASTEXITCODE -ne 0) {
    throw "Ruff formatting check failed!"
}

Write-Host "::endgroup::"

Get-ChildItem python -Directory |
Where-Object { Test-Path "$($_.FullName)/test_solution.py" } |
ForEach-Object {

    $day = $_.Name

    Write-Host "::group::Run test $day"

    docker run --rm `
        -v "${PWD}:/workspace" `
        -w /workspace `
        python-env `
        python -m unittest discover -s "python/$day" -v

    Write-Host "::endgroup::"
}