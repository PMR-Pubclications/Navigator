<?php
declare(strict_types=1);

header('X-Content-Type-Options: nosniff');

$trustMainUrls = [
    'style_css' => 'https://github.com/PMR-Pubclications/Trust-Main/blob/main/asset%2Fcss%2Fstyle.css',
    'sidebar_php' => 'https://github.com/PMR-Pubclications/Trust-Main/blob/main/includes%2Fsidebar.php',
    'meta_php' => 'https://github.com/PMR-Pubclications/Trust-Main/blob/main/includes%2Fmeta.php',
    'header_php' => 'https://github.com/PMR-Pubclications/Trust-Main/blob/main/includes%2Fheader.php',
    'footer_php' => 'https://github.com/PMR-Pubclications/Trust-Main/blob/main/includes%2Ffooter.php',
    'evidence_dispatch_php' => 'https://github.com/PMR-Pubclications/Trust-Main/blob/main/includes%2Fevidence_dispatch.php',
    'generate_client_key_csr_cpp' => 'https://github.com/PMR-Pubclications/Trust-Main/blob/main/includes%2Fsecurity%2FGenerateClientKeyAndCSR.cpp',
];

$repositoryUrls = [
    'audio_video_engine_cpp' => 'https://github.com/PMR-Pubclications/AudioVideoEngine-CPP/tree/main/src',
    'car_controller_hpp' => 'https://github.com/Tole1775/Navigator/blob/main/Car%2Fscripts%2Fmodels%2Fvehicle_controller.hpp',
    'car_controller_cpp' => 'https://github.com/Tole1775/Navigator/blob/main/Car%2Fscripts%2Fmodels%2Fvehicle_controller.cpp',
    'boat_controller_hpp' => 'https://github.com/Tole1775/Navigator/blob/main/Boat%2Fscripts%2Fmodels%2Fvehicle_controller.hpp',
    'boat_controller_cpp' => 'https://github.com/Tole1775/Navigator/blob/main/Boat%2Fscripts%2Fmodels%2Fvehicle_controller.cpp',
    'plane_controller_hpp' => 'https://github.com/Tole1775/Navigator/blob/main/Plane%2Fscripts%2Fmodels%2Fvehicle_controller.hpp',
    'plane_controller_cpp' => 'https://github.com/Tole1775/Navigator/blob/main/Plane%2Fscripts%2Fmodels%2Fvehicle_controller.cpp',
    'sub_controller_hpp' => 'https://github.com/Tole1775/Navigator/blob/main/Sub%2Fscripts%2Fmodels%2Fvehicle_controller.hpp',
    'sub_controller_cpp' => 'https://github.com/Tole1775/Navigator/blob/main/Sub%2Fscripts%2Fmodels%2Fvehicle_controller.cpp',
    'plane_turret' => 'https://github.com/Tole1775/Navigator/blob/main/Plane%2Fscripts%2Fmodel%2Fsub_turret_hook.hpp%20%2F%20.cpp',
    'sub_turret' => 'https://github.com/Tole1775/Navigator/blob/main/Sub%2Fscripts%2Fmodel%2Fsub_turret_hook.hpp%20%2F%20.cpp',
] + $trustMainUrls;

$catalog = [
    'ford|f-150' => [
        'domain' => 'car',
        'year' => 2025,
        'make' => 'Ford',
        'model' => 'F-150',
        'fuel_capacity_l' => 98.4,
        'fuel_load_l' => 80.0,
        'length_m' => 5.89,
        'width_m' => 2.03,
        'height_m' => 1.96,
        'turning_radius_m' => 6.85,
        'curb_weight_kg' => 2180.0,
        'burn_rate_l_per_100km' => 11.8,
        'cam_mount_fwd_m' => 1.45,
        'cam_mount_lat_m' => 0.0,
        'cam_mount_vert_m' => 1.82,
    ],
    'toyota|camry' => [
        'domain' => 'car',
        'year' => 2025,
        'make' => 'Toyota',
        'model' => 'Camry',
        'fuel_capacity_l' => 59.8,
        'fuel_load_l' => 50.0,
        'length_m' => 4.92,
        'width_m' => 1.84,
        'height_m' => 1.45,
        'turning_radius_m' => 5.70,
        'curb_weight_kg' => 1580.0,
        'burn_rate_l_per_100km' => 5.1,
        'cam_mount_fwd_m' => 1.15,
        'cam_mount_lat_m' => 0.0,
        'cam_mount_vert_m' => 1.38,
    ],
    'defender|patrol-27' => [
        'domain' => 'boat',
        'year' => 2026,
        'make' => 'Defender',
        'model' => 'Patrol 27',
        'fuel_capacity_l' => 567.0,
        'fuel_load_l' => 450.0,
        'length_m' => 8.23,
        'width_m' => 2.59,
        'height_m' => 2.45,
        'turning_radius_m' => 7.50,
        'curb_weight_kg' => 3450.0,
        'burn_rate_l_per_100km' => 42.0,
        'cam_mount_fwd_m' => 3.10,
        'cam_mount_lat_m' => 0.0,
        'cam_mount_vert_m' => 2.30,
    ],
    'cessna|172s skyhawk' => [
        'domain' => 'plane',
        'year' => 2025,
        'make' => 'Cessna',
        'model' => '172S Skyhawk',
        'fuel_capacity_l' => 212.0,
        'fuel_load_l' => 180.0,
        'length_m' => 8.28,
        'width_m' => 11.00,
        'height_m' => 2.72,
        'turning_radius_m' => 4.60,
        'curb_weight_kg' => 767.0,
        'burn_rate_l_per_100km' => 18.5,
        'cam_mount_fwd_m' => 1.20,
        'cam_mount_lat_m' => 0.0,
        'cam_mount_vert_m' => 1.15,
    ],
    'annon|auv-mk1' => [
        'domain' => 'sub',
        'year' => 2026,
        'make' => 'Annon',
        'model' => 'AUV-Mk1',
        'fuel_capacity_l' => 120.0,
        'fuel_load_l' => 100.0,
        'length_m' => 6.40,
        'width_m' => 1.35,
        'height_m' => 1.50,
        'turning_radius_m' => 3.80,
        'curb_weight_kg' => 1850.0,
        'burn_rate_l_per_100km' => 9.5,
        'cam_mount_fwd_m' => 2.75,
        'cam_mount_lat_m' => 0.0,
        'cam_mount_vert_m' => 0.65,
    ],
];

function decode_vin_year_local(string $vin): ?int {
    $clean = strtoupper(trim($vin));
    if (strlen($clean) < 10) {
        return null;
    }
    $yearMap = [
        'A' => 2010, 'B' => 2011, 'C' => 2012, 'D' => 2013, 'E' => 2014,
        'F' => 2015, 'G' => 2016, 'H' => 2017, 'J' => 2018, 'K' => 2019,
        'L' => 2020, 'M' => 2021, 'N' => 2022, 'P' => 2023, 'R' => 2024,
        'S' => 2025, 'T' => 2026, 'V' => 2027, 'W' => 2028, 'X' => 2029,
        'Y' => 2030, '1' => 2001, '2' => 2002, '3' => 2003, '4' => 2004,
        '5' => 2005, '6' => 2006, '7' => 2007, '8' => 2008, '9' => 2009,
    ];
    return $yearMap[$clean[9]] ?? null;
}

function fetch_nhtsa_vin_data(string $vin): array {
    $clean = strtoupper(preg_replace('/[^A-HJ-NPR-Z0-9]/i', '', $vin) ?? '');
    if (strlen($clean) < 11) {
        return ['vin_clean' => $clean, 'nhtsa_used' => false, 'make' => '', 'model' => '', 'year' => decode_vin_year_local($clean)];
    }
    $url = 'https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVinValues/' . rawurlencode($clean) . '?format=json';
    $ctx = stream_context_create([
        'http' => [
            'timeout' => 3.0,
            'ignore_errors' => true,
        ],
    ]);
    $raw = @file_get_contents($url, false, $ctx);
    if ($raw === false) {
        return ['vin_clean' => $clean, 'nhtsa_used' => false, 'make' => '', 'model' => '', 'year' => decode_vin_year_local($clean)];
    }
    $decoded = json_decode($raw, true);
    $row = $decoded['Results'][0] ?? [];
    $make = trim((string)($row['Make'] ?? ''));
    $model = trim((string)($row['Model'] ?? ''));
    $yearRaw = trim((string)($row['ModelYear'] ?? ''));
    $year = ctype_digit($yearRaw) ? (int)$yearRaw : decode_vin_year_local($clean);
    return [
        'vin_clean' => $clean,
        'nhtsa_used' => ($make !== '' || $model !== ''),
        'make' => $make,
        'model' => $model,
        'year' => $year,
    ];
}

function compute_handling_from_specs(array $spec, float $headingDeltaDeg, float $speedMps): array {
    $domain = strtolower((string)($spec['domain'] ?? 'car'));
    $lengthM = (float)($spec['length_m'] ?? 0.0);
    $widthM = (float)($spec['width_m'] ?? 0.0);
    $turnRadiusM = (float)($spec['turning_radius_m'] ?? 0.0);
    $curbWeightKg = (float)($spec['curb_weight_kg'] ?? 0.0);
    $fuelLoadL = (float)($spec['fuel_load_l'] ?? 0.0);

    $loadedMassKg = $curbWeightKg + ($fuelLoadL * 0.80);
    $turningDiameterM = $turnRadiusM * 2.0;
    $sweptPathWidthM = $widthM + ($turningDiameterM > 0.0 ? ($widthM * 0.15) : 0.0);
    $minClearanceCorridorM = max($widthM, $sweptPathWidthM);
    $lengthToWidthRatio = ($widthM > 0.0) ? ($lengthM / $widthM) : 0.0;

    $wrappedYawDeg = fmod($headingDeltaDeg + 180.0, 360.0);
    if ($wrappedYawDeg < 0.0) {
        $wrappedYawDeg += 360.0;
    }
    $wrappedYawDeg -= 180.0;

    $turnArcLengthM = ($turnRadiusM > 0.0) ? ($turnRadiusM * abs($wrappedYawDeg) * (M_PI / 180.0)) : 0.0;
    $inertialFactor = ($loadedMassKg > 0.0 && $speedMps > 0.0) ? ($loadedMassKg * $speedMps * 0.001) : 0.0;

    return [
        'domain' => $domain,
        'loaded_mass_kg' => round($loadedMassKg, 2),
        'turning_radius_m' => $turnRadiusM,
        'turning_diameter_m' => round($turningDiameterM, 3),
        'min_corridor_width_m' => round($minClearanceCorridorM, 3),
        'length_to_width_ratio' => round($lengthToWidthRatio, 3),
        'wrapped_yaw_delta_deg' => round($wrappedYawDeg, 3),
        'turn_arc_length_m' => round($turnArcLengthM, 3),
        'inertial_load_index' => round($inertialFactor, 3),
    ];
}

function manipulate_domain_urls(array $repoUrls, string $domain, array $spec, array $handling, float $tripKm, string $vin): array {
    $normDomain = in_array($domain, ['car', 'boat', 'plane', 'sub'], true) ? $domain : 'car';
    $query = http_build_query([
        'domain' => $normDomain,
        'vin' => strtoupper(trim($vin)),
        'make' => (string)($spec['make'] ?? ''),
        'model' => (string)($spec['model'] ?? ''),
        'length_m' => (float)($spec['length_m'] ?? 0.0),
        'width_m' => (float)($spec['width_m'] ?? 0.0),
        'turning_radius_m' => (float)($spec['turning_radius_m'] ?? 0.0),
        'min_corridor_width_m' => $handling['min_corridor_width_m'] ?? 0.0,
        'wrapped_yaw_delta_deg' => $handling['wrapped_yaw_delta_deg'] ?? 0.0,
        'fuel_capacity_l' => (float)($spec['fuel_capacity_l'] ?? 0.0),
        'fuel_load_l' => (float)($spec['fuel_load_l'] ?? 0.0),
        'trip_km' => $tripKm,
    ]);

    $domainKeys = [
        'car' => ['car_controller_hpp', 'car_controller_cpp'],
        'boat' => ['boat_controller_hpp', 'boat_controller_cpp'],
        'plane' => ['plane_controller_hpp', 'plane_controller_cpp', 'plane_turret'],
        'sub' => ['sub_controller_hpp', 'sub_controller_cpp', 'sub_turret'],
    ];

    $manipulated = [];
    foreach ($repoUrls as $key => $baseUrl) {
        $manipulated[$key] = [
            'base_url' => $baseUrl,
            'decoded_path' => rawurldecode((string)parse_url($baseUrl, PHP_URL_PATH)),
            'bound_url' => $baseUrl . '#' . $query,
        ];
    }

    $activeUrls = [];
    foreach ($domainKeys[$normDomain] as $k) {
        $activeUrls[$k] = $manipulated[$k];
    }

    return [
        'active_domain' => $normDomain,
        'active_domain_controllers' => $activeUrls,
        'trust_main_includes' => [
            'style_css' => $manipulated['style_css'],
            'meta_php' => $manipulated['meta_php'],
            'header_php' => $manipulated['header_php'],
            'sidebar_php' => $manipulated['sidebar_php'],
            'footer_php' => $manipulated['footer_php'],
            'evidence_dispatch_php' => $manipulated['evidence_dispatch_php'],
            'generate_client_key_csr_cpp' => $manipulated['generate_client_key_csr_cpp'],
        ],
        'audio_video_engine_cpp' => $manipulated['audio_video_engine_cpp'],
        'all_targets' => $manipulated,
    ];
}

function compute_summary(array $spec, float $tripKm, float $headingDeltaDeg, float $speedMps, string $vin, array $lookupMeta, array $repoUrls): array {
    $domain = strtolower((string)($spec['domain'] ?? 'car'));
    $fuelCap = (float)($spec['fuel_capacity_l'] ?? 0.0);
    $fuelLoad = (float)($spec['fuel_load_l'] ?? 0.0);
    $lengthM = (float)($spec['length_m'] ?? 0.0);
    $widthM = (float)($spec['width_m'] ?? 0.0);
    $heightM = (float)($spec['height_m'] ?? 0.0);
    $turnRadiusM = (float)($spec['turning_radius_m'] ?? 0.0);
    $curbWeightKg = (float)($spec['curb_weight_kg'] ?? 0.0);
    $burnRate = (float)($spec['burn_rate_l_per_100km'] ?? 0.0);

    $fuelNeededL = ($tripKm / 100.0) * $burnRate;
    $fuelRemainingL = $fuelLoad - $fuelNeededL;
    $handling = compute_handling_from_specs($spec, $headingDeltaDeg, $speedMps);

    return [
        'vin' => strtoupper(trim($vin)),
        'vehicle' => trim((string)($spec['make'] ?? '')) . ' ' . trim((string)($spec['model'] ?? '')),
        'domain' => $domain,
        'year' => $spec['year'] ?? null,
        'specs' => [
            'fuel_capacity_l' => $fuelCap,
            'fuel_load_l' => $fuelLoad,
            'length_m' => $lengthM,
            'width_m' => $widthM,
            'height_m' => $heightM,
            'turning_radius_m' => $turnRadiusM,
            'curb_weight_kg' => $curbWeightKg,
            'burn_rate_l_per_100km' => $burnRate,
        ],
        'handling' => $handling,
        'mount_and_envelope' => [
            'cam_mount_fwd_m' => (float)($spec['cam_mount_fwd_m'] ?? 0.0),
            'cam_mount_lat_m' => (float)($spec['cam_mount_lat_m'] ?? 0.0),
            'cam_mount_vert_m' => (float)($spec['cam_mount_vert_m'] ?? 0.0),
        ],
        'trip' => [
            'trip_distance_km' => $tripKm,
            'fuel_needed_l' => round($fuelNeededL, 3),
            'fuel_remaining_l' => round($fuelRemainingL, 3),
        ],
        'url_cascade' => manipulate_domain_urls($repoUrls, $domain, $spec, $handling, $tripKm, $vin),
        'lookup_meta' => $lookupMeta,
        'guardrail_disclosure' => [
            'bundled_filters_active' => false,
            'spatial_offset_applied' => false,
            'output_clamping_enabled' => false,
            'fallback_mode' => 'none',
            'note' => 'Direct unmasked handling and URL bindings from VIN/make/model specs; no hidden offset or clamp applied.',
        ],
    ];
}

if ($_SERVER['REQUEST_METHOD'] === 'GET' && (($_GET['action'] ?? '') === 'status')) {
    header('Content-Type: application/json; charset=utf-8');
    echo json_encode([
        'status' => 'live',
        'repository_urls' => $repositoryUrls,
        'domains' => ['car', 'boat', 'plane', 'sub'],
    ], JSON_PRETTY_PRINT);
    exit;
}

if ($_SERVER['REQUEST_METHOD'] === 'POST' && (($_GET['action'] ?? '') === 'lookup')) {
    header('Content-Type: application/json; charset=utf-8');
    $input = json_decode(file_get_contents('php://input') ?: '{}', true) ?: [];
    $vin = (string)($input['vin'] ?? '');
    $makeInput = trim((string)($input['make'] ?? ''));
    $modelInput = trim((string)($input['model'] ?? ''));
    $domainInput = strtolower(trim((string)($input['domain'] ?? 'car')));
    $tripKm = (float)($input['trip_km'] ?? 0.0);
    $headingDeltaDeg = (float)($input['heading_delta_deg'] ?? 35.0);
    $speedMps = (float)($input['speed_mps'] ?? 15.0);

    $vinInfo = fetch_nhtsa_vin_data($vin);
    $make = $makeInput !== '' ? $makeInput : ($vinInfo['make'] !== '' ? $vinInfo['make'] : 'Ford');
    $model = $modelInput !== '' ? $modelInput : ($vinInfo['model'] !== '' ? $vinInfo['model'] : 'F-150');
    $key = strtolower($make) . '|' . strtolower($model);

    if (isset($catalog[$key])) {
        $spec = $catalog[$key];
        $matchedCatalog = true;
    } else {
        $matchedCatalog = false;
        $spec = [
            'domain' => $domainInput !== '' ? $domainInput : 'car',
            'year' => $vinInfo['year'] ?? 2026,
            'make' => $make,
            'model' => $model,
            'fuel_capacity_l' => 0.0,
            'fuel_load_l' => 0.0,
            'length_m' => 0.0,
            'width_m' => 0.0,
            'height_m' => 0.0,
            'turning_radius_m' => 0.0,
            'curb_weight_kg' => 0.0,
            'burn_rate_l_per_100km' => 0.0,
            'cam_mount_fwd_m' => 0.0,
            'cam_mount_lat_m' => 0.0,
            'cam_mount_vert_m' => 0.0,
        ];
    }
    if ($vinInfo['year'] !== null) {
        $spec['year'] = $vinInfo['year'];
    }

    echo json_encode([
        'spec' => $spec,
        'summary' => compute_summary($spec, $tripKm, $headingDeltaDeg, $speedMps, $vin, [
            'catalog_match' => $matchedCatalog,
            'vin_clean' => $vinInfo['vin_clean'],
            'nhtsa_vin_decoded' => $vinInfo['nhtsa_used'],
        ], $repositoryUrls),
    ], JSON_PRETTY_PRINT);
    exit;
}
?>
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Trust-Main / Navigator — Live VIN & Vehicle Handling Console</title>
  <!-- Trust-Main stylesheet & module references -->
  <link rel="stylesheet" href="<?php echo htmlspecialchars($trustMainUrls['style_css'], ENT_QUOTES, 'UTF-8'); ?>" />
  <style>
    :root {
      --tm-bg: #090d0a;
      --tm-panel: #0f1611;
      --tm-input-bg: #070b08;
      --tm-fg: #39ff14;
      --tm-border: #39ff14;
      --tm-divider: #1e4d16;
    }
    * { box-sizing: border-box; }
    body.trust-main-theme {
      margin: 0;
      padding: 24px;
      background: var(--tm-bg);
      color: var(--tm-fg);
      font-family: "Courier New", Courier, monospace;
      line-height: 1.45;
    }
    .tm-header, .tm-footer {
      border: 1px solid var(--tm-border);
      background: var(--tm-panel);
      padding: 12px 16px;
      margin-bottom: 18px;
    }
    .tm-footer {
      margin-top: 18px;
      margin-bottom: 0;
      font-size: 12px;
    }
    .tm-shell {
      display: grid;
      grid-template-columns: 260px 1fr;
      gap: 18px;
      align-items: start;
    }
    @media (max-width: 820px) {
      .tm-shell { grid-template-columns: 1fr; }
    }
    .tm-sidebar, .card {
      background: var(--tm-panel);
      border: 1px solid var(--tm-border);
      padding: 16px;
    }
    .tm-sidebar h2, .card h2 {
      margin-top: 0;
      font-size: 15px;
      border-bottom: 1px solid var(--tm-divider);
      padding-bottom: 8px;
    }
    .tm-nav-list {
      list-style: none;
      padding: 0;
      margin: 0;
    }
    .tm-nav-list li {
      margin-bottom: 8px;
      font-size: 12px;
      word-break: break-all;
    }
    .tm-nav-list a {
      color: var(--tm-fg);
    }
    .layout {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 18px;
    }
    label {
      display: block;
      margin-top: 10px;
      font-size: 12px;
    }
    input, select, button {
      width: 100%;
      margin-top: 4px;
      padding: 8px;
      background: var(--tm-input-bg);
      color: var(--tm-fg);
      border: 1px solid var(--tm-border);
      font-family: inherit;
      font-size: 13px;
    }
    button {
      margin-top: 14px;
      font-weight: bold;
      cursor: pointer;
      background: #132615;
    }
    button:hover { background: #1c381f; }
    pre {
      background: var(--tm-input-bg);
      border: 1px dashed var(--tm-border);
      padding: 12px;
      overflow-x: auto;
      font-size: 12px;
      line-height: 1.45;
      margin: 0;
    }
  </style>
</head>
<body class="trust-main-theme">
  <header class="tm-header" aria-label="Trust-Main Header">
    <h1>TRUST-MAIN // NAVIGATOR LIVE VIN &amp; VEHICLE HANDLING INTERFACE</h1>
  </header>

  <div class="tm-shell">
    <aside class="tm-sidebar" aria-label="Trust-Main Modules">
      <h2>TRUST-MAIN &amp; SECURITY LINKS</h2>
      <ul class="tm-nav-list">
        <?php foreach ($trustMainUrls as $label => $url): ?>
          <li>
            <strong><?php echo htmlspecialchars($label, ENT_QUOTES, 'UTF-8'); ?>:</strong><br />
            <a href="<?php echo htmlspecialchars($url, ENT_QUOTES, 'UTF-8'); ?>"><?php echo htmlspecialchars($url, ENT_QUOTES, 'UTF-8'); ?></a>
          </li>
        <?php endforeach; ?>
      </ul>
    </aside>

    <main>
      <div class="layout">
        <div class="card">
          <h2>1. VIN, Make, Model &amp; Handling Input</h2>
          <label>VIN Number
            <input id="vin" type="text" placeholder="e.g. 1FTFW1E84RFA12345" />
          </label>
          <label>Make
            <input id="make" type="text" value="Ford" />
          </label>
          <label>Model
            <input id="model" type="text" value="F-150" />
          </label>
          <label>Domain
            <select id="domain">
              <option value="car">car</option>
              <option value="boat">boat</option>
              <option value="plane">plane</option>
              <option value="sub">sub</option>
            </select>
          </label>
          <label>Planned Trip Distance (km)
            <input id="trip_km" type="number" step="0.1" value="150.0" />
          </label>
          <label>Target Heading Delta (deg)
            <input id="heading_delta_deg" type="number" step="0.1" value="35.0" />
          </label>
          <label>Current Speed (m/s)
            <input id="speed_mps" type="number" step="0.1" value="15.0" />
          </label>
          <button type="button" onclick="lookupVehicle()">PULL UP SPECS, HANDLING &amp; URLS</button>
        </div>

        <div class="card">
          <h2>2. Vehicle Dimensions, Fuel &amp; Turning Radius</h2>
          <label>Year <input id="year" type="number" step="1" value="2025" /></label>
          <label>Fuel Capacity (L) <input id="fuel_capacity_l" type="number" step="0.1" value="98.4" /></label>
          <label>Current Fuel Load (L) <input id="fuel_load_l" type="number" step="0.1" value="80.0" /></label>
          <label>Length (m) <input id="length_m" type="number" step="0.01" value="5.89" /></label>
          <label>Width (m) <input id="width_m" type="number" step="0.01" value="2.03" /></label>
          <label>Height (m) <input id="height_m" type="number" step="0.01" value="1.96" /></label>
          <label>Turning Radius (m) <input id="turning_radius_m" type="number" step="0.01" value="6.85" /></label>
          <label>Curb Weight (kg) <input id="curb_weight_kg" type="number" step="1" value="2180" /></label>
          <label>Burn Rate (L / 100 km) <input id="burn_rate_l_per_100km" type="number" step="0.1" value="11.8" /></label>
          <label>Mount Forward (m) <input id="cam_mount_fwd_m" type="number" step="0.01" value="1.45" /></label>
          <label>Mount Lateral (m) <input id="cam_mount_lat_m" type="number" step="0.01" value="0.0" /></label>
          <label>Mount Vertical (m) <input id="cam_mount_vert_m" type="number" step="0.01" value="1.82" /></label>
        </div>
      </div>

      <div class="card" style="margin-top: 18px;">
        <h2>3. Live Specs, Handling &amp; URL Cascade Output</h2>
        <pre id="output"></pre>
      </div>
    </main>
  </div>

  <footer class="tm-footer" aria-label="Trust-Main Footer">
    Trust-Main CSS &amp; Module References Embedded | Direct Unmasked Calculations | Zero Hidden Offsets
  </footer>

  <script>
    async function lookupVehicle() {
      const payload = {
        vin: document.getElementById("vin").value,
        make: document.getElementById("make").value,
        model: document.getElementById("model").value,
        domain: document.getElementById("domain").value,
        trip_km: parseFloat(document.getElementById("trip_km").value || "0"),
        heading_delta_deg: parseFloat(document.getElementById("heading_delta_deg").value || "0"),
        speed_mps: parseFloat(document.getElementById("speed_mps").value || "0")
      };

      const res = await fetch("?action=lookup", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });
      const data = await res.json();

      if (data.spec) {
        document.getElementById("make").value = data.spec.make ?? payload.make;
        document.getElementById("model").value = data.spec.model ?? payload.model;
        document.getElementById("domain").value = data.spec.domain ?? payload.domain;
        document.getElementById("year").value = data.spec.year ?? "";
        document.getElementById("fuel_capacity_l").value = data.spec.fuel_capacity_l ?? 0;
        document.getElementById("fuel_load_l").value = data.spec.fuel_load_l ?? 0;
        document.getElementById("length_m").value = data.spec.length_m ?? 0;
        document.getElementById("width_m").value = data.spec.width_m ?? 0;
        document.getElementById("height_m").value = data.spec.height_m ?? 0;
        document.getElementById("turning_radius_m").value = data.spec.turning_radius_m ?? 0;
        document.getElementById("curb_weight_kg").value = data.spec.curb_weight_kg ?? 0;
        document.getElementById("burn_rate_l_per_100km").value = data.spec.burn_rate_l_per_100km ?? 0;
        document.getElementById("cam_mount_fwd_m").value = data.spec.cam_mount_fwd_m ?? 0;
        document.getElementById("cam_mount_lat_m").value = data.spec.cam_mount_lat_m ?? 0;
        document.getElementById("cam_mount_vert_m").value = data.spec.cam_mount_vert_m ?? 0;
      }

      document.getElementById("output").textContent = JSON.stringify(data.summary, null, 2);
    }

    lookupVehicle();
  </script>
</body>
</html>
