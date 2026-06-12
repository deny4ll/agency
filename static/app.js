document.addEventListener('DOMContentLoaded', () => {
  const form        = document.getElementById('trip-form');
  const submitBtn   = document.getElementById('submit-btn');
  const btnText     = document.getElementById('btn-text');
  const spinner     = document.getElementById('spinner');
  const errorBanner = document.getElementById('error-banner');
  const infoBanner  = document.getElementById('info-banner');
  const results     = document.getElementById('results');

  // ── Helpers ───────────────────────────────────────────
  const $ = id => document.getElementById(id);
  const money = v => typeof v === 'number' ? '$' + v.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) : v;
  const pct   = v => Math.round(v * 100) + '%';

  function showError(msg) {
    errorBanner.textContent = '⚠️  ' + msg;
    errorBanner.style.display = 'block';
    infoBanner.style.display = 'none';
  }
  function showInfo(msg) {
    infoBanner.textContent = 'ℹ️  ' + msg;
    infoBanner.style.display = 'block';
    errorBanner.style.display = 'none';
  }
  function clearBanners() {
    errorBanner.style.display = 'none';
    infoBanner.style.display  = 'none';
  }

  function setLoading(on) {
    submitBtn.disabled   = on;
    spinner.style.display = on ? 'block' : 'none';
    btnText.textContent  = on ? 'Buscando…' : 'Buscar plan';
  }

  function applyPreferenceDependencies() {
    const locationType = $('location_type').value;
    const tripStyle = $('trip_style').value;
    const climate = $('climate').value;
    const waterPreference = $('water_preference').value;
    const wavesPreference = $('waves_preference').value;
    const accessibilityLevel = $('accessibility_level').value;

    const beachRelated = locationType === 'beach' || locationType === 'mixed';

    $('waves_preference').disabled = !beachRelated;
    $('water_preference').disabled = !beachRelated;

    if (!beachRelated) {
      $('waves_preference').value = 'any';
      $('water_preference').value = 'any';
      $('beach').checked = false;
      $('good_waves').checked = false;
      $('warm_water').checked = false;
    }

    if (locationType === 'beach') {
      $('beach').checked = true;
    }

    if (locationType === 'rural' || tripStyle === 'nature') {
      $('wild_nature').checked = true;
    }

    if (locationType === 'city') {
      $('accessible_location').checked = true;
    }

    if (tripStyle === 'surf') {
      $('beach').checked = true;
      $('good_waves').checked = true;
      if (beachRelated) {
        $('waves_preference').value = 'excellent';
      }
    }

    if (tripStyle === 'culture') {
      $('good_waves').checked = false;
      if (beachRelated) {
        $('waves_preference').value = 'any';
      }
    }

    if (climate === 'cold') {
      $('warm_weather').checked = false;
    } else {
      $('warm_weather').checked = true;
    }

    if (waterPreference === 'warm') {
      $('warm_water').checked = true;
    } else if (waterPreference === 'any') {
      $('warm_water').checked = false;
    }

    if (wavesPreference === 'excellent' || wavesPreference === 'good') {
      $('good_waves').checked = true;
    } else if (wavesPreference === 'any') {
      $('good_waves').checked = false;
    }

    if (accessibilityLevel === 'high') {
      $('accessible_location').checked = true;
    }
    if (accessibilityLevel === 'low') {
      $('accessible_location').checked = false;
    }
  }

  // ── Validation ────────────────────────────────────────
  function validate() {
    let ok = true;
    const dateRe = /^\d{2}\/\d{2}$/;

    const fields = ['budget', 'origin', 'start_date', 'end_date'];
    fields.forEach(id => {
      const el = $(id);
      el.classList.remove('error');
      if (!el.value.trim()) { el.classList.add('error'); ok = false; }
    });

    if ($('budget').value <= 0) { $('budget').classList.add('error'); ok = false; }

    if ($('start_date').value && !dateRe.test($('start_date').value)) {
      $('start_date').classList.add('error'); ok = false;
    }
    if ($('end_date').value && !dateRe.test($('end_date').value)) {
      $('end_date').classList.add('error'); ok = false;
    }

    return ok;
  }

  // ── Submit ────────────────────────────────────────────
  form.addEventListener('submit', async e => {
    e.preventDefault();
    clearBanners();
    results.innerHTML = '';
    results.style.display = 'none';

    if (!validate()) {
      showError('Por favor completá todos los campos requeridos con el formato correcto.');
      return;
    }

    const payload = {
      budget_usd:  parseFloat($('budget').value),
      start_date:  $('start_date').value.trim(),
      end_date:    $('end_date').value.trim(),
      origin:      $('origin').value.trim(),
      preferences: {
        beach: $('beach').checked,
        warm_weather: $('warm_weather').checked,
        good_waves: $('good_waves').checked,
        warm_water: $('warm_water').checked,
        wild_nature: $('wild_nature').checked,
        accessible_location: $('accessible_location').checked,
        location_type: $('location_type').value,
        climate: $('climate').value,
        trip_style: $('trip_style').value,
        accessibility_level: $('accessibility_level').value,
        nightlife: $('nightlife').value,
        budget_style: $('budget_style').value,
        water_preference: $('water_preference').value,
        waves_preference: $('waves_preference').value,
        accommodation_type: $('accommodation_type').value,
        location_priority: $('location_priority').value,
        climate_priority: $('climate_priority').value,
        waves_priority: $('waves_priority').value,
        water_priority: $('water_priority').value,
        nature_priority: $('nature_priority').value,
        accessibility_priority: $('accessibility_priority').value,
        budget_priority: $('budget_priority').value,
      }
    };

    setLoading(true);
    try {
      const res = await fetch('/plan', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });

      if (!res.ok) {
        const err = await res.json().catch(() => ({}));
        showError(err.detail || `Error del servidor (${res.status})`);
        return;
      }

      const data = await res.json();
      renderResult(data);
    } catch (err) {
      showError('No se pudo conectar con el servidor. Verificá que esté corriendo.');
    } finally {
      setLoading(false);
    }
  });

  // ── Reset ─────────────────────────────────────────────
  form.addEventListener('reset', () => {
    clearBanners();
    results.innerHTML = '';
    results.style.display = 'none';
    document.querySelectorAll('input.error').forEach(el => el.classList.remove('error'));
    setTimeout(applyPreferenceDependencies, 0);
  });

  [
    'location_type',
    'trip_style',
    'climate',
    'water_preference',
    'waves_preference',
    'accessibility_level'
  ].forEach(id => {
    $(id).addEventListener('change', applyPreferenceDependencies);
  });

  applyPreferenceDependencies();

  // ── Render ────────────────────────────────────────────
  function renderResult(data) {
    const rec  = data.recommended_option;
    const cost = rec.cost_breakdown;
    const scoreVal = Math.round(rec.score * 100);

    results.innerHTML = `
      <!-- Recommended -->
      <div class="card">
        <div class="result-header">
          <h2>📍 ${rec.destination_name}, ${rec.destination_country}</h2>
          <span class="badge">Recomendado</span>
        </div>

        <div style="margin-bottom:16px">
          <div style="font-size:.85rem;color:var(--gray-600);margin-bottom:4px;font-weight:500">
            Score de compatibilidad
          </div>
          <div class="score-row">
            <div class="score-bar-bg">
              <div class="score-bar-fill" style="width:${scoreVal}%"></div>
            </div>
            <span class="score-label">${scoreVal}%</span>
          </div>
        </div>

        <div style="font-size:.85rem;color:var(--gray-600);margin-bottom:10px">
          ${rec.nights} noches · Salida ${data.request.start_date} → Regreso ${data.request.end_date}
        </div>

        <table class="cost-table">
          <tr><td>✈️  Vuelos</td>           <td>${money(cost.flights_usd)}</td></tr>
          <tr><td>🏨 Alojamiento</td>        <td>${money(cost.lodging_usd)}</td></tr>
          <tr><td>🚗 Transporte interno</td> <td>${money(cost.internal_transport_usd)}</td></tr>
          <tr><td>🍽️  Comida</td>            <td>${money(cost.food_usd)}</td></tr>
          <tr><td>🎯 Actividades</td>        <td>${money(cost.activities_usd)}</td></tr>
          <tr><td>🛡️  Contingencia</td>      <td>${money(cost.contingency_usd)}</td></tr>
          <tr class="total-row"><td>💰 Total estimado</td><td>${money(cost.total_usd)}</td></tr>
          <tr class="remaining-row"><td>✅ Presupuesto restante</td><td>${money(cost.remaining_usd)}</td></tr>
        </table>
      </div>

      <!-- Alternatives -->
      ${renderAlternatives(data.alternatives)}

      <!-- Local Tours -->
      ${renderTours(data.local_tours)}

      <!-- Itinerary -->
      ${renderItinerary(data.itinerary)}
    `;

    results.style.display = 'block';
    results.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function renderAlternatives(alts) {
    if (!alts || !alts.length) return '';
    const items = alts.map(a => `
      <li class="alt-item">
        <div>
          <strong>${a.destination_name}</strong>
          <span class="alt-meta">, ${a.destination_country} · ${a.nights} noches</span>
        </div>
        <div style="text-align:right">
          <div style="font-weight:600">${money(a.cost_breakdown.total_usd)}</div>
          <div class="alt-meta">score ${Math.round(a.score * 100)}%</div>
        </div>
      </li>
    `).join('');

    return `
      <div class="card">
        <div class="card-title">Alternativas</div>
        <ul class="alt-list">${items}</ul>
      </div>
    `;
  }

  // ── Tours ─────────────────────────────────────────────
  function stars(rating) {
    const full  = Math.floor(rating);
    const half  = rating - full >= 0.5 ? 1 : 0;
    const empty = 5 - full - half;
    return '★'.repeat(full) + (half ? '½' : '') + '☆'.repeat(empty);
  }

  function diffClass(difficulty) {
    const map = { 'Fácil': 'diff-easy', 'Moderado': 'diff-medium', 'Difícil': 'diff-hard' };
    return map[difficulty] || 'diff-easy';
  }

  function renderTours(tours) {
    if (!tours || !tours.length) return '';

    const cards = tours.map(t => {
      const highlightItems = t.highlights
        .map(h => `<li>${h}</li>`)
        .join('');

      const includedChips = t.included
        .map(i => `<span class="included-chip">${i}</span>`)
        .join('');

      const participants = t.max_participants
        ? `${t.min_participants}–${t.max_participants} personas`
        : `mín. ${t.min_participants} persona`;

      return `
        <div class="tour-card">
          <div class="tour-header">
            <span class="tour-name">${t.name}</span>
            <span class="tour-category">${t.category}</span>
          </div>

          <div class="tour-rating">
            <span class="stars">${stars(t.user_rating)}</span>
            <span class="rating-val">${t.user_rating.toFixed(1)}</span>
            <span class="review-count">(${t.review_count.toLocaleString()} reseñas)</span>
          </div>

          <p class="tour-desc">${t.description}</p>

          <ul class="tour-highlights">${highlightItems}</ul>

          <div>
            <div style="font-size:.78rem;font-weight:600;color:var(--gray-600);margin-bottom:5px">Incluye</div>
            <div class="included-list">${includedChips}</div>
          </div>

          <div class="tour-footer">
            <div class="tour-meta">
              <span class="tour-price">${money(t.price_usd)} <span style="font-size:.75rem;font-weight:400;color:var(--gray-400)">/ persona</span></span>
              <span class="tour-duration">⏱ ${t.duration_hours}h · ${participants}</span>
            </div>
            <div class="tour-meta-right">
              <span class="tour-difficulty ${diffClass(t.difficulty)}">${t.difficulty}</span>
              <a class="tour-link"
                 href="${t.provider_url}"
                 target="_blank"
                 rel="noopener noreferrer">
                ${t.provider}
                <svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M6 3H3a1 1 0 0 0-1 1v9a1 1 0 0 0 1 1h9a1 1 0 0 0 1-1v-3"/>
                  <path d="M9 1h6m0 0v6m0-6L7 9"/>
                </svg>
              </a>
            </div>
          </div>
        </div>
      `;
    }).join('');

    return `
      <div class="card">
        <div class="card-title">🗺️ Tours locales recomendados</div>
        <div class="tours-grid">${cards}</div>
      </div>
    `;
  }

  function renderItinerary(days) {    if (!days || !days.length) return '';
    const items = days.map(d => `
      <li class="itin-item">
        <div class="day-num">${d.day}</div>
        <div class="itin-text">
          <strong>${d.title}</strong>
          <span>${d.focus}</span>
        </div>
      </li>
    `).join('');

    return `
      <div class="card">
        <div class="card-title">Itinerario sugerido</div>
        <ul class="itinerary-list">${items}</ul>
      </div>
    `;
  }

});
