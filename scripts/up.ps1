Param(
    [switch]$Build
)

if ($Build) {
    docker compose up -d --build
} else {
    docker compose up -d
}

Write-Host "Stack is starting. Open Redpanda Console at http://localhost:8080 and Metabase at http://localhost:3000"


