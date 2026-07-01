let allowedCount = 0;
let deniedCount = 0;
let html5QrCode = null;

function showResult(data) {
  const el = document.getElementById('scan-result');
  const v = data.visit || {};
  const ok = data.success;
  if (ok) allowedCount++; else deniedCount++;
  document.getElementById('stat-allowed').textContent = allowedCount;
  document.getElementById('stat-denied').textContent = deniedCount;

  el.innerHTML = `
    <div class="text-center mb-4">
      <div class="inline-block px-4 py-2 rounded-full text-white font-bold ${ok ? 'bg-green-600' : 'bg-red-600'}">${data.result}</div>
      <p class="mt-2 text-sm ${ok ? 'text-green-700' : 'text-red-700'}">${data.message}</p>
    </div>
    ${v.visitor_name ? `
    <div class="space-y-2 text-sm border-t pt-4">
      <div class="flex justify-between"><span class="text-gray-500">Visitor</span><strong>${v.visitor_name}</strong></div>
      <div class="flex justify-between"><span class="text-gray-500">Host</span><span>${v.host_name}</span></div>
      <div class="flex justify-between"><span class="text-gray-500">Type</span><span>${v.visitor_type}</span></div>
      <div class="flex justify-between"><span class="text-gray-500">Zones</span><span>${(v.zones||[]).join(', ')}</span></div>
      <div class="flex justify-between"><span class="text-gray-500">Valid until</span><span>${v.valid_to ? new Date(v.valid_to).toLocaleString() : '—'}</span></div>
      ${v.aadhaar_last4 ? `<div class="flex justify-between"><span class="text-gray-500">ID</span><span>XXXX ${v.aadhaar_last4}</span></div>` : ''}
    </div>` : ''}
  `;
}

async function processScan(qrPayload) {
  const gateId = document.getElementById('gate-select').value;
  const direction = document.getElementById('direction-select').value;
  const offline = !navigator.onLine;
  const form = new FormData();
  form.append('qr_payload', qrPayload);
  form.append('gate_id', gateId);
  form.append('direction', direction);
  form.append('offline', offline);

  try {
    const res = await fetch('/api/scan', { method: 'POST', body: form });
    const data = await res.json();
    showResult(data);
  } catch (e) {
    showResult({ success: false, result: 'ERROR', message: 'Network error. Use offline bundle.' });
  }
}

document.addEventListener('DOMContentLoaded', () => {
  html5QrCode = new Html5Qrcode('qr-reader');
  html5QrCode.start(
    { facingMode: 'environment' },
    { fps: 10, qrbox: { width: 250, height: 250 } },
    (decoded) => { processScan(decoded); html5QrCode.pause(); setTimeout(() => html5QrCode.resume(), 2000); },
    () => {}
  ).catch(() => {
    document.getElementById('qr-reader').innerHTML = '<p class="p-4 text-sm text-amber-700 bg-amber-50">Camera unavailable. Use manual QR entry below.</p>';
  });

  document.getElementById('manual-scan').addEventListener('click', () => {
    const v = document.getElementById('manual-qr').value.trim();
    if (v) processScan(v);
  });

  document.getElementById('btn-emergency').addEventListener('click', () => {
    document.getElementById('emergency-modal').classList.remove('hidden');
  });
  document.getElementById('cancel-emergency').addEventListener('click', () => {
    document.getElementById('emergency-modal').classList.add('hidden');
  });
  document.getElementById('emergency-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const form = new FormData(e.target);
    form.append('gate_id', document.getElementById('gate-select').value);
    await fetch('/api/guard/emergency', { method: 'POST', body: form });
    document.getElementById('emergency-modal').classList.add('hidden');
    alert('Emergency logged. Proceed with protocol.');
  });

  document.getElementById('sync-offline').addEventListener('click', async () => {
    const res = await fetch('/api/guard/offline-bundle');
    const data = await res.json();
    localStorage.setItem('vms_offline_bundle', JSON.stringify(data));
    alert(`Synced ${data.passes.length} passes for offline use.`);
  });

  window.addEventListener('offline', () => {
    document.getElementById('online-status').textContent = '● Offline';
    document.getElementById('online-status').className = 'text-red-600';
  });
  window.addEventListener('online', () => {
    document.getElementById('online-status').textContent = '● Online';
    document.getElementById('online-status').className = 'text-green-600';
  });
});
