# AtmoSync project scaffold - fixed version
# Save this script inside your project root and run it from PowerShell.
# Existing files are preserved.

$ErrorActionPreference = "Stop"
$ProjectRoot = $PSScriptRoot

if ([string]::IsNullOrWhiteSpace($ProjectRoot) -or -not (Test-Path $ProjectRoot)) {
    throw "Could not identify the project folder. Save this script inside your AtmoSync project folder."
}

$directories = @(
    "config",
    "data/historical",
    "data/processed",
    "data/cache",
    "data/reference",
    "services",
    "core",
    "analytics",
    "visualization",
    "components",
    "pages",
    "utils",
    "tests",
    "assets/images",
    "assets/styles",
    "assets/geojson",
    "logs"
)

$files = @(
    "app.py", "requirements.txt", "README.md", ".env", ".env.example", ".gitignore",
    "config/__init__.py", "config/settings.py", "config/constants.py", "config/api_config.py", "config/theme.py",
    "data/historical/environmental_15_years.csv", "data/processed/.gitkeep", "data/cache/.gitkeep",
    "data/reference/india_states.csv", "data/reference/india_districts.csv", "data/reference/pollutant_reference.csv",
    "services/__init__.py", "services/historical_data_service.py", "services/cpcb_service.py",
    "services/google_aqi_service.py", "services/openaq_service.py", "services/openmeteo_service.py",
    "services/google_weather_service.py", "services/live_weather_service.py", "services/live_aqi_service.py",
    "services/api_manager.py",
    "core/__init__.py", "core/data_processor.py", "core/data_validator.py", "core/data_normalizer.py",
    "core/data_loader.py", "core/geography.py", "core/coordinate_mapper.py", "core/cache_manager.py",
    "core/data_quality.py",
    "analytics/__init__.py", "analytics/pollution_analysis.py", "analytics/trend_analysis.py",
    "analytics/location_comparison.py", "analytics/anomaly_detection.py", "analytics/environmental_insights.py",
    "analytics/climate_analysis.py", "analytics/seasonal_analysis.py", "analytics/rainfall_analysis.py",
    "analytics/weather_aqi_correlation.py", "analytics/historical_vs_live.py", "analytics/forecasting.py",
    "visualization/__init__.py", "visualization/india_map.py", "visualization/state_map.py",
    "visualization/district_map.py", "visualization/pollution_charts.py", "visualization/weather_charts.py",
    "visualization/comparison_charts.py", "visualization/historical_charts.py", "visualization/climate_charts.py",
    "visualization/live_weather_charts.py", "visualization/live_aqi_charts.py",
    "components/__init__.py", "components/sidebar.py", "components/header.py", "components/metric_cards.py",
    "components/filters.py", "components/data_status.py", "components/insights_panel.py",
    "components/live_status.py", "components/location_selector.py", "components/comparison_panel.py",
    "pages/1_India_Overview.py", "pages/2_State_Analysis.py", "pages/3_District_Analysis.py",
    "pages/4_Location_Comparison.py", "pages/5_Historical_Trends.py", "pages/6_Weather_Analysis.py",
    "pages/7_Environmental_Reports.py", "pages/8_Live_Overview.py", "pages/9_Live_Weather.py",
    "pages/10_Live_AQI.py", "pages/11_Live_Location_Map.py", "pages/12_Historical_vs_Live.py",
    "utils/__init__.py", "utils/helpers.py", "utils/date_utils.py", "utils/unit_converter.py",
    "utils/error_handler.py", "utils/logger.py", "utils/export_utils.py",
    "tests/__init__.py", "tests/test_historical_data.py", "tests/test_cpcb_service.py",
    "tests/test_google_aqi.py", "tests/test_openaq.py", "tests/test_weather.py",
    "tests/test_data_processor.py", "tests/test_data_validator.py", "tests/test_geography.py",
    "tests/test_analytics.py", "tests/test_historical_vs_live.py",
    "assets/images/logo.png", "assets/styles/custom.css",
    "assets/geojson/india_states.geojson", "assets/geojson/india_districts.geojson",
    "logs/.gitkeep"
)

# Create every directory using an absolute path based on this script's location.
foreach ($directory in $directories) {
    $fullDirectory = Join-Path $ProjectRoot ($directory -replace '/', '\')
    New-Item -ItemType Directory -Path $fullDirectory -Force | Out-Null
}

$created = 0
$existing = 0

foreach ($file in $files) {
    $relativePath = $file -replace '/', '\'
    $fullPath = Join-Path $ProjectRoot $relativePath
    $parentPath = Split-Path -Parent $fullPath

    if (-not (Test-Path -LiteralPath $parentPath -PathType Container)) {
        New-Item -ItemType Directory -Path $parentPath -Force | Out-Null
    }

    if (-not (Test-Path -LiteralPath $fullPath)) {
        New-Item -ItemType File -Path $fullPath -Force | Out-Null
        $created++
    }
    else {
        $existing++
    }
}

Write-Host ""
Write-Host "AtmoSync folder structure is ready." -ForegroundColor Green
Write-Host "Project folder: $ProjectRoot"
Write-Host "New files created: $created"
Write-Host "Existing files preserved: $existing"
Write-Host ""
Write-Host "IMPORTANT: These are empty placeholders. Add your real dataset, API keys,"
Write-Host "valid GeoJSON files, logo image, and implementation code separately."
