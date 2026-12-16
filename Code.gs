/**
 * KAS AYARAL FAMILY - Google Apps Script (v2: Tabungan, Bisnis, & Saldo Aset)
 * Cara pakai:
 * 1. Tempel di Extensions > Apps Script (timpa seluruh kode lama).
 * 2. Jalankan fungsi setupSheets() sekali dari editor (akan otomatis menambah tab Aset & update rekening).
 * 3. Klik Deploy > Manage deployments > ikon Pensil (Edit) > Version: New version > Deploy.
 */
const CONFIG = {
  PIN: '1105', // GANTI dengan PIN keluarga Anda
  REKENING: ['Suami', 'Istri', 'Tabungan', 'Bisnis'],
  INPUTTER: ['Suami', 'Istri'],
  TZ: 'Asia/Jakarta'
};

// ===== MASTER KATEGORI: [Jenis, Kategori, Sub-kategori, Kelompok] =====
const IN = 'Pemasukan', LV = 'Kebutuhan', PY = 'Keinginan', LN = 'Lainnya';
const M = (jenis, kat, subs) => subs.map(s => [jenis, kat, s[0], s[1]]);
const MASTER_DATA = [].concat(
  M('Masuk', 'Gaji & TPP', [['Gaji Pokok', IN], ['TPP', IN], ['Tunjangan Lain', IN]]),
  M('Masuk', 'Honor', [['Honor Kegiatan', IN], ['Honor Narasumber/Lainnya', IN]]),
  M('Masuk', 'Perjadin', [['Umum', IN]]),
  M('Masuk', 'Usaha/Sampingan', [['Umum', IN]]),
  M('Masuk', 'Lainnya (masuk)', [['Umum', IN]]),
  M('Keluar', 'Bahan Mentah', [['Sayur & Buah', LV], ['Daging/Ikan/Telur', LV], ['Sembako', LV], ['Bumbu', LV], ['Air Galon', LV], ['Gas LPG', LV]]),
  M('Keluar', 'Jajan & Kuliner', [['Jajanan', PY], ['Makan di Luar', PY], ['Minuman/Kopi', PY], ['Camilan/Permen', PY]]),
  M('Keluar', 'Tagihan Rutin', [['PDAM', LV], ['Listrik', LV], ['Internet Rumah', LV], ['Pulsa/Paket Data', LV]]),
  M('Keluar', 'Transportasi', [['BBM', LV], ['Servis & Suku Cadang', LV], ['Pajak & STNK', LV], ['Parkir & Tol', LV], ['Ojol/Angkutan Umum', PY]]),
  M('Keluar', 'Kebutuhan Rumah', [['Perabot', LV], ['Kebersihan', LV], ['Perbaikan', LV], ['Perlengkapan Anak', LV]]),
  M('Keluar', 'Pendidikan', [['SPP/Uang Sekolah', LV], ['Buku & Alat Tulis', LV], ['Les/Kursus', PY], ['Kegiatan Sekolah', LV]]),
  M('Keluar', 'Kesehatan', [['Obat', LV], ['Dokter/Klinik', LV], ['Vitamin', PY]]),
  M('Keluar', 'Pakaian', [['Seragam & Pakaian Utama', LV], ['Pakaian Gaya', PY]]),
  M('Keluar', 'Perawatan Diri', [['Umum', PY]]),
  M('Keluar', 'Rekreasi', [['Umum', PY]]),
  M('Keluar', 'Sosial', [['Zakat/Infaq', LV], ['Sumbangan', LV], ['Arisan/Iuran', LV]]),
  M('Keluar', 'Hadiah/Hajatan', [['Umum', PY]]),
  M('Keluar', 'Lainnya', [['Umum', LN]])
);

function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu('Keuangan')
    .addItem('Setup / Migrasi Sheet', 'setupSheets')
    .addItem('Refresh Dashboard', 'refreshDashboard')
    .addToUi();
}

// ===== SETUP & MIGRASI AMAN =====
function setupSheets() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  ss.setSpreadsheetTimeZone(CONFIG.TZ);
  const get = n => ss.getSheetByName(n) || ss.insertSheet(n);
  const trx = get('Transaksi'), trf = get('Transfer'), mst = get('Master'),
        tgt = get('Target'), rek = get('Rekening'), dash = get('Dashboard'),
        bud = get('Budget'), aset = get('Aset');

  headers_(trx, ['ID', 'Tanggal', 'Jenis', 'Kategori', 'Sub-kategori', 'Kelompok', 'Jumlah', 'Rekening', 'Inputter', 'Catatan', 'Timestamp']);
  headers_(trf, ['ID', 'Tanggal', 'Dari', 'Ke', 'Jumlah', 'Inputter', 'Catatan', 'Timestamp']);
  headers_(mst, ['Jenis', 'Kategori', 'Sub-kategori', 'Kelompok', 'Status']);
  headers_(tgt, ['Bulan', 'Tipe', 'Kategori', 'Target']);
  headers_(rek, ['Rekening', 'Saldo Awal', 'Masuk', 'Keluar', 'Transfer Masuk', 'Transfer Keluar', 'Saldo Sekarang']);
  headers_(aset, ['ID', 'Tipe', 'Nama Aset', 'Mode Hitung', 'Jumlah/Gram', 'Harga Satuan', 'Nilai Total', 'Catatan', 'Update Terakhir']);

  // Migrasi teks 'Saving' -> 'Tabungan' pada data lama agar riwayat tetap nyambung
  migrateSavingText_(trx, 8);
  migrateSavingText_(trf, 3);
  migrateSavingText_(trf, 4);

  if (mst.getLastRow() <= 1) {
    mst.getRange(2, 1, MASTER_DATA.length, 5).setValues(MASTER_DATA.map(r => r.concat('Aktif')));
  }
  migrateMaster_(mst);

  headers_(bud, ['Kategori', 'Budget Bulanan', 'Detail Sub']);
  if (bud.getLastRow() <= 1) {
    const bc = keluarCats_().concat(['Target Tabungan']).map(c => [c, '', '']);
    bud.getRange(2, 1, bc.length, 3).setValues(bc);
    bud.getRange('B2:B').setNumberFormat('#,##0');
  }

  // Pertahankan Saldo Awal lama jika sheet Rekening sudah berisi data
  const oldSaldoAwal = {};
  if (rek.getLastRow() > 1) {
    rek.getRange(2, 1, rek.getLastRow() - 1, 2).getValues().forEach(r => {
      const key = r[0] === 'Saving' ? 'Tabungan' : r[0];
      if (key) oldSaldoAwal[key] = Number(r[1]) || 0;
    });
  }
  const rowsRek = CONFIG.REKENING.map((n, i) => {
    const r = i + 2;
    return [
      n,
      oldSaldoAwal[n] || 0,
      `=SUMIFS(Transaksi!$G:$G,Transaksi!$H:$H,$A${r},Transaksi!$C:$C,"Masuk")`,
      `=SUMIFS(Transaksi!$G:$G,Transaksi!$H:$H,$A${r},Transaksi!$C:$C,"Keluar")`,
      `=SUMIFS(Transfer!$E:$E,Transfer!$D:$D,$A${r})`,
      `=SUMIFS(Transfer!$E:$E,Transfer!$C:$C,$A${r})`,
      `=B${r}+C${r}-D${r}+E${r}-F${r}`
    ];
  });
  rek.getRange(2, 1, rowsRek.length, 7).setValues(rowsRek);
  rek.getRange(2, 2, rowsRek.length, 6).setNumberFormat('#,##0');
  rek.getRange(2, 2, rowsRek.length, 1).setBackground('#fff2cc'); // isi saldo awal manual

  // Inisialisasi baris khusus Harga Emas Acuan di sheet Aset jika belum ada
  setupAsetSheet_(aset);

  trx.getRange('B2:B').setNumberFormat('dd/mm/yyyy');
  trx.getRange('G2:G').setNumberFormat('#,##0');
  trx.getRange('K2:K').setNumberFormat('dd/mm/yyyy hh:mm');
  trf.getRange('B2:B').setNumberFormat('dd/mm/yyyy');
  trf.getRange('E2:E').setNumberFormat('#,##0');
  trf.getRange('H2:H').setNumberFormat('dd/mm/yyyy hh:mm');
  tgt.getRange('A2:A').setNumberFormat('mmmm yyyy');
  tgt.getRange('D2:D').setNumberFormat('#,##0');

  const dv = list => SpreadsheetApp.newDataValidation().requireValueInList(list, true).setAllowInvalid(false).build();
  trx.getRange('C2:C1000').setDataValidation(dv(['Masuk', 'Keluar']));
  trx.getRange('H2:H1000').setDataValidation(dv(CONFIG.REKENING));
  trx.getRange('I2:I1000').setDataValidation(dv(CONFIG.INPUTTER));
  trf.getRange('C2:D1000').setDataValidation(dv(CONFIG.REKENING));
  trf.getRange('F2:F1000').setDataValidation(dv(CONFIG.INPUTTER));
  tgt.getRange('B2:B1000').setDataValidation(dv(['Batas Kategori', 'Target Tabungan']));
  mst.getRange('E2:E1000').setDataValidation(dv(['Aktif', 'Sembunyi']));

  buildDashboard_(dash);
  ['Sheet1', 'Lembar1'].forEach(n => {
    const s = ss.getSheetByName(n);
    if (s && s.getLastRow() === 0 && ss.getSheets().length > 1) ss.deleteSheet(s);
  });
  ss.setActiveSheet(dash);
  ss.moveActiveSheet(1);
}

function migrateSavingText_(sh, col) {
  const n = sh.getLastRow() - 1;
  if (n < 1) return;
  const rng = sh.getRange(2, col, n, 1);
  const vals = rng.getValues();
  let changed = false;
  vals.forEach(r => {
    if (r[0] === 'Saving') { r[0] = 'Tabungan'; changed = true; }
  });
  if (changed) rng.setValues(vals);
}

function setupAsetSheet_(aset) {
  // Baris 2 dikhususkan untuk parameter Harga Emas/gram (ID: GOLD_PRICE)
  if (aset.getLastRow() <= 1 || aset.getRange('A2').getValue() !== 'GOLD_PRICE') {
    if (aset.getLastRow() > 1) aset.insertRowBefore(2);
    aset.getRange(2, 1, 1, 9).setValues([[
      'GOLD_PRICE', 'Harga Emas', 'Harga Emas per Gram', 'Harga Acuan', 1, 0, 0, 'Harga acuan emas per gram (update dari Pengaturan)', new Date()
    ]]);
  }
  aset.getRange(2, 1, 1, 9).setBackground('#fff2cc');
  aset.getRange('E2:E').setNumberFormat('#,##0.###');
  aset.getRange('F2:G').setNumberFormat('#,##0');
  aset.getRange('I2:I').setNumberFormat('dd/mm/yyyy hh:mm');
}

function refreshDashboard() {
  buildDashboard_(SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Dashboard'));
}

function headers_(sh, arr) {
  if (sh.getLastRow() === 0) sh.getRange(1, 1, 1, arr.length).setValues([arr]);
  sh.getRange(1, 1, 1, arr.length).setFontWeight('bold').setBackground('#d9ead3');
  sh.setFrozenRows(1);
}

function buildDashboard_(d) {
  const keep = d.getRange('B2').getValue();
  d.clear();
  d.clearConditionalFormatRules();
  const per = (sheet) => `${sheet}!$B:$B,">="&$B$3,${sheet}!$B:$B,"<"&$B$4`;
  const sumT = (jenis, extra) => `=SUMIFS(Transaksi!$G:$G,Transaksi!$C:$C,"${jenis}",${extra || ''}${per('Transaksi')})`;
  const kel = k => sumT('Keluar', `Transaksi!$F:$F,"${k}",`);
  const sv = `=SUMIFS(Transfer!$E:$E,Transfer!$D:$D,"Tabungan",${per('Transfer')})-SUMIFS(Transfer!$E:$E,Transfer!$C:$C,"Tabungan",${per('Transfer')})`;

  d.getRange('A1').setValue('KAS AYARAL FAMILY - DASHBOARD').setFontWeight('bold').setFontSize(14);
  d.getRange('A2').setValue('Bulan (ketik tanggal apa saja di bulan itu)');
  if (keep) d.getRange('B2').setValue(keep); else d.getRange('B2').setFormula('=TODAY()');
  d.getRange('B2').setNumberFormat('mmmm yyyy').setBackground('#fff2cc');
  d.getRange('A3:B4').setValues([['Awal bulan', ''], ['Awal bulan berikut', '']]);
  d.getRange('B3').setFormula('=DATE(YEAR(B2),MONTH(B2),1)');
  d.getRange('B4').setFormula('=EDATE(B3,1)');
  d.getRange('B3:B4').setNumberFormat('dd/mm/yyyy').setFontColor('#999999');

  d.getRange('A6:A10').setValues([
    ['Total Masuk'],
    ['Total Keluar'],
    ['Selisih'],
    ['Total Saldo Rekening Likuid'],
    ['Total Saldo Aset Non-Likuid']
  ]);
  d.getRange('B6').setFormula(sumT('Masuk'));
  d.getRange('B7').setFormula(sumT('Keluar'));
  d.getRange('B8').setFormula('=B6-B7');
  d.getRange('B9').setFormula(`=SUM(Rekening!G2:G${CONFIG.REKENING.length + 1})`);
  d.getRange('B10').setFormula('=SUM(Aset!G3:G)');

  d.getRange('A12:C12').setValues([['Kelompok', 'Jumlah', '% dari Pemasukan']]).setFontWeight('bold').setBackground('#d9ead3');
  d.getRange('A13:A16').setValues([['Kebutuhan'], ['Keinginan'], ['Tabungan'], ['Lainnya']]);
  d.getRange('B13').setFormula(kel('Kebutuhan'));
  d.getRange('B14').setFormula(kel('Keinginan'));
  d.getRange('B15').setFormula(sv);
  d.getRange('B16').setFormula(kel('Lainnya'));
  for (let r = 13; r <= 16; r++) d.getRange('C' + r).setFormula(`=IF($B$6=0,"",B${r}/$B$6)`);
  d.getRange('C13:C16').setNumberFormat('0%');

  d.getRange('A18:A20').setValues([['Target Tabungan'], ['Tercapai'], ['Progres']]);
  const ovS = 'SUMIFS(Target!$D:$D,Target!$A:$A,$B$3,Target!$B:$B,"Target Tabungan")';
  d.getRange('B18').setFormula(`=IF(${ovS}>0,${ovS},SUMIFS(Budget!$B:$B,Budget!$A:$A,"Target Tabungan"))`);
  d.getRange('B19').setFormula('=B15');
  d.getRange('B20').setFormula('=IF(B18=0,"",B19/B18)').setNumberFormat('0%');

  const cats = keluarCats_();
  d.getRange('A22:E22').setValues([['Kategori Pengeluaran', 'Realisasi', 'Target', 'Sisa', '%']]).setFontWeight('bold').setBackground('#d9ead3');
  const ov = r => `SUMIFS(Target!$D:$D,Target!$A:$A,$B$3,Target!$B:$B,"Batas Kategori",Target!$C:$C,$A${r})`;
  const rows = cats.map((c, i) => {
    const r = 23 + i;
    return [c,
      `=SUMIFS(Transaksi!$G:$G,Transaksi!$C:$C,"Keluar",Transaksi!$D:$D,$A${r},${per('Transaksi')})`,
      `=IF(${ov(r)}>0,${ov(r)},SUMIFS(Budget!$B:$B,Budget!$A:$A,$A${r}))`,
      `=IF(C${r}=0,"",C${r}-B${r})`,
      `=IF(C${r}=0,"",B${r}/C${r})`];
  });
  d.getRange(23, 1, rows.length, 5).setFormulas(rows);
  d.getRange(23, 5, rows.length, 1).setNumberFormat('0%');

  d.getRange('B6:B10').setNumberFormat('#,##0');
  d.getRange('B13:B16').setNumberFormat('#,##0');
  d.getRange('B18:B19').setNumberFormat('#,##0');
  d.getRange(23, 2, rows.length, 3).setNumberFormat('#,##0');
  d.setColumnWidth(1, 260); d.setColumnWidth(2, 130); d.setColumnWidth(3, 130);

  const pr = d.getRange(23, 5, rows.length, 1);
  d.setConditionalFormatRules([
    SpreadsheetApp.newConditionalFormatRule().whenNumberGreaterThanOrEqualTo(1).setBackground('#f4c7c3').setRanges([pr]).build(),
    SpreadsheetApp.newConditionalFormatRule().whenNumberGreaterThanOrEqualTo(0.8).setBackground('#fff2cc').setRanges([pr]).build()
  ]);
}

// ===== API UNTUK WEB =====
function doGet(e) {
  try {
    const p = e.parameter || {};
    checkPin_(p.pin);
    if (p.action === 'init') return json_(getInit_());
    if (p.action === 'riwayat') return json_(getRiwayat_(p));
    if (p.action === 'dashboard') return json_(getDashboard_(p));
    throw new Error('Action tidak dikenal');
  } catch (err) { return json_({ error: err.message }); }
}

function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents);
    checkPin_(d.pin);
    const lock = LockService.getScriptLock();
    lock.waitLock(20000);
    try {
      if (d.action === 'saveBatch') return json_(saveBatch_(d));
      if (d.action === 'saveTransfer') return json_(saveTransfer_(d));
      if (d.action === 'editTrx') return json_(editTrx_(d));
      if (d.action === 'editTransfer') return json_(editTransfer_(d));
      if (d.action === 'delete') return json_(deleteRow_(d));
      if (d.action === 'saveBudget') return json_(saveBudget_(d));
      if (d.action === 'addSub') return json_(addSub_(d));
      if (d.action === 'setSub') return json_(setSub_(d));
      // Endpoint baru untuk Saldo Aset & Harga Emas
      if (d.action === 'saveGoldPrice') return json_(saveGoldPrice_(d));
      if (d.action === 'saveAsset') return json_(saveAsset_(d));
      if (d.action === 'deleteAsset') return json_(deleteAsset_(d));
    } finally { lock.releaseLock(); }
    throw new Error('Action tidak dikenal');
  } catch (err) { return json_({ error: err.message }); }
}

function checkPin_(pin) { if (String(pin) !== CONFIG.PIN) throw new Error('PIN salah'); }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function sheet_(n) {
  const s = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(n);
  if (!s) throw new Error('Sheet "' + n + '" tidak ditemukan. Jalankan setupSheets() dulu.');
  return s;
}
function uid_() { return Utilities.getUuid().substring(0, 8); }
function parseDate_(s) { return Utilities.parseDate(s, CONFIG.TZ, 'yyyy-MM-dd'); }
function fmtDate_(v) { return Utilities.formatDate(new Date(v), CONFIG.TZ, 'yyyy-MM-dd'); }

function masterRows_() {
  const m = sheet_('Master');
  const n = m.getLastRow() - 1;
  return n > 0 ? m.getRange(2, 1, n, 5).getValues() : [];
}

// ===== MANAJEMEN ASET NON-LIKUID (EMAS, TANAH, LAINNYA) =====
function getAsetData_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName('Aset');
  if (!sh) {
    sh = ss.insertSheet('Aset');
    headers_(sh, ['ID', 'Tipe', 'Nama Aset', 'Mode Hitung', 'Jumlah/Gram', 'Harga Satuan', 'Nilai Total', 'Catatan', 'Update Terakhir']);
    setupAsetSheet_(sh);
  }
  const last = sh.getLastRow();
  let hargaEmas = 0;
  const items = [];
  if (last >= 2) {
    const vals = sh.getRange(2, 1, last - 1, 9).getValues();
    vals.forEach(r => {
      if (r[0] === 'GOLD_PRICE') {
        hargaEmas = Number(r[5]) || 0;
        return;
      }
      if (!r[0]) return;
      const mode = r[3] || (r[1] === 'Emas' ? 'Gram' : 'Nominal');
      const qty = Number(r[4]) || 0;
      const harga = mode === 'Gram' ? hargaEmas : (Number(r[5]) || 0);
      const total = mode === 'Gram' ? Math.round(qty * hargaEmas) : (Number(r[6]) || harga);
      items.push({
        id: r[0],
        tipe: r[1] || 'Lainnya',
        nama: r[2] || '',
        mode: mode,
        gram: mode === 'Gram' ? qty : null,
        hargaSatuan: harga,
        nilai: total,
        catatan: r[7] || '',
        updatedAt: r[8] ? fmtDate_(r[8]) : ''
      });
    });
  }
  const totalAset = items.reduce((t, it) => t + (Number(it.nilai) || 0), 0);
  return { hargaEmas: hargaEmas, total: totalAset, items: items };
}

function saveGoldPrice_(d) {
  const harga = Number(d.hargaEmas);
  if (!(harga >= 0)) throw new Error('Harga emas tidak valid');
  const sh = sheet_('Aset');
  setupAsetSheet_(sh);
  const now = new Date();
  sh.getRange(2, 6).setValue(harga);
  sh.getRange(2, 9).setValue(now);

  // Perbarui kolom Nilai Total & Harga Satuan untuk semua item bertipe Gram di sheet Aset
  const last = sh.getLastRow();
  if (last >= 3) {
    const rng = sh.getRange(3, 1, last - 2, 9);
    const vals = rng.getValues();
    vals.forEach(r => {
      if (r[3] === 'Gram' || r[1] === 'Emas') {
        const gram = Number(r[4]) || 0;
        r[5] = harga;
        r[6] = Math.round(gram * harga);
        r[8] = now;
      }
    });
    rng.setValues(vals);
  }
  return { ok: true, aset: getAsetData_(), init: getInit_() };
}

function saveAsset_(d) {
  const sh = sheet_('Aset');
  setupAsetSheet_(sh);
  const tipe = ['Emas', 'Tanah', 'Lainnya'].indexOf(d.tipe) >= 0 ? d.tipe : 'Lainnya';
  const nama = String(d.nama || '').trim();
  if (!nama) throw new Error('Nama aset wajib diisi');

  const asetNow = getAsetData_();
  const isGram = tipe === 'Emas' && d.mode !== 'Nominal';
  const mode = isGram ? 'Gram' : 'Nominal';
  let qty = 1, hargaSatuan = 0, nilaiTotal = 0;

  if (isGram) {
    qty = Number(d.gram);
    if (!(qty > 0)) throw new Error('Berat emas (gram) harus lebih dari 0');
    hargaSatuan = asetNow.hargaEmas;
    nilaiTotal = Math.round(qty * hargaSatuan);
  } else {
    nilaiTotal = Number(d.nilai);
    if (!(nilaiTotal >= 0)) throw new Error('Nilai aset tidak valid');
    hargaSatuan = nilaiTotal;
  }

  const catatan = String(d.catatan || '').trim();
  const now = new Date();
  const last = sh.getLastRow();

  if (d.id) {
    const ids = sh.getRange(1, 1, last, 1).getValues().map(r => r[0]);
    const idx = ids.indexOf(d.id);
    if (idx < 2) throw new Error('Item aset tidak ditemukan');
    sh.getRange(idx + 1, 2, 1, 8).setValues([[tipe, nama, mode, qty, hargaSatuan, nilaiTotal, catatan, now]]);
  } else {
    sh.appendRow([uid_(), tipe, nama, mode, qty, hargaSatuan, nilaiTotal, catatan, now]);
  }
  return { ok: true, aset: getAsetData_(), init: getInit_() };
}

function deleteAsset_(d) {
  if (!d.id || d.id === 'GOLD_PRICE') throw new Error('ID aset tidak valid');
  const sh = sheet_('Aset');
  const ids = sh.getRange(1, 1, sh.getLastRow(), 1).getValues().map(r => r[0]);
  const idx = ids.indexOf(d.id);
  if (idx < 2) throw new Error('Item aset tidak ditemukan');
  sh.deleteRow(idx + 1);
  return { ok: true, aset: getAsetData_(), init: getInit_() };
}

function getInit_() {
  const rek = sheet_('Rekening').getRange(2, 1, CONFIG.REKENING.length, 7).getValues();
  return {
    master: masterRows_().map(r => ({ jenis: r[0], kategori: r[1], sub: r[2], kelompok: r[3], status: r[4] || 'Aktif' })),
    budget: getBudget_(),
    subBudget: getSubBudget_(),
    rekening: rek.map(r => ({ nama: r[0], saldo: r[6] })),
    aset: getAsetData_(),
    inputter: CONFIG.INPUTTER
  };
}

function saveBatch_(d) {
  if (CONFIG.INPUTTER.indexOf(d.inputter) < 0) throw new Error('Inputter tidak valid');
  const map = {};
  masterRows_().forEach(r => { if ((r[4] || 'Aktif') === 'Aktif') map[r[0] + '|' + r[1] + '|' + r[2]] = r[3]; });
  const now = new Date();
  const rows = (d.rows || []).map((r, i) => {
    const n = 'Baris ' + (i + 1) + ': ';
    const key = r.jenis + '|' + r.kategori + '|' + r.sub;
    if (!(key in map)) throw new Error(n + 'kategori/sub-kategori tidak valid');
    if (CONFIG.REKENING.indexOf(r.rekening) < 0) throw new Error(n + 'rekening tidak valid');
    if (!(Number(r.jumlah) > 0)) throw new Error(n + 'jumlah harus lebih dari 0');
    if (r.kategori === 'Lainnya' && !String(r.catatan || '').trim()) throw new Error(n + 'catatan wajib untuk kategori Lainnya');
    return [uid_(), parseDate_(r.tanggal), r.jenis, r.kategori, r.sub, map[key], Number(r.jumlah), r.rekening, d.inputter, r.catatan || '', now];
  });
  if (rows.length) {
    const sh = sheet_('Transaksi');
    sh.getRange(sh.getLastRow() + 1, 1, rows.length, 11).setValues(rows);
  }
  return { ok: true, saved: rows.length, init: getInit_() };
}

function saveTransfer_(d) {
  if (CONFIG.INPUTTER.indexOf(d.inputter) < 0) throw new Error('Inputter tidak valid');
  if (CONFIG.REKENING.indexOf(d.dari) < 0 || CONFIG.REKENING.indexOf(d.ke) < 0) throw new Error('Rekening tidak valid');
  if (d.dari === d.ke) throw new Error('Rekening asal dan tujuan harus berbeda');
  if (!(Number(d.jumlah) > 0)) throw new Error('Jumlah harus lebih dari 0');
  const sh = sheet_('Transfer');
  sh.appendRow([uid_(), parseDate_(d.tanggal), d.dari, d.ke, Number(d.jumlah), d.inputter, d.catatan || '', new Date()]);
  return { ok: true, init: getInit_() };
}

function deleteRow_(d) {
  if (['Transaksi', 'Transfer'].indexOf(d.sheet) < 0) throw new Error('Sheet tidak valid');
  const sh = sheet_(d.sheet);
  const ids = sh.getRange(1, 1, sh.getLastRow(), 1).getValues().map(r => r[0]);
  const idx = ids.indexOf(d.id);
  if (idx < 1) throw new Error('ID tidak ditemukan');
  sh.deleteRow(idx + 1);
  return { ok: true, init: getInit_() };
}
function editTrx_(d) {
  const sh = sheet_('Transaksi');
  const last = sh.getLastRow();
  if (last < 2) throw new Error('Data transaksi kosong');
  const ids = sh.getRange(1, 1, last, 1).getValues().map(r => r[0]);
  const idx = ids.indexOf(d.id);
  if (idx < 1) throw new Error('ID transaksi tidak ditemukan');
  if (CONFIG.REKENING.indexOf(d.rekening) < 0) throw new Error('Rekening tidak valid');
  if (!(Number(d.jumlah) > 0)) throw new Error('Jumlah harus lebih dari 0');
  const map = {};
  masterRows_().forEach(r => { if ((r[4] || 'Aktif') === 'Aktif') map[r[0] + '|' + r[1] + '|' + r[2]] = r[3]; });
  const key = d.jenis + '|' + d.kategori + '|' + d.sub;
  if (!(key in map)) throw new Error('Kategori/sub-kategori tidak valid');
  if (d.kategori === 'Lainnya' && !String(d.catatan || '').trim()) throw new Error('Catatan wajib untuk kategori Lainnya');

  sh.getRange(idx + 1, 2, 1, 7).setValues([[
    parseDate_(d.tanggal), d.jenis, d.kategori, d.sub, map[key], Number(d.jumlah), d.rekening
  ]]);
  sh.getRange(idx + 1, 10).setValue(d.catatan || '');
  return { ok: true, init: getInit_() };
}

function editTransfer_(d) {
  const sh = sheet_('Transfer');
  const last = sh.getLastRow();
  if (last < 2) throw new Error('Data transfer kosong');
  const ids = sh.getRange(1, 1, last, 1).getValues().map(r => r[0]);
  const idx = ids.indexOf(d.id);
  if (idx < 1) throw new Error('ID transfer tidak ditemukan');
  if (CONFIG.REKENING.indexOf(d.dari) < 0 || CONFIG.REKENING.indexOf(d.ke) < 0) throw new Error('Rekening tidak valid');
  if (d.dari === d.ke) throw new Error('Rekening asal dan tujuan harus berbeda');
  if (!(Number(d.jumlah) > 0)) throw new Error('Jumlah harus lebih dari 0');

  sh.getRange(idx + 1, 2, 1, 4).setValues([[
    parseDate_(d.tanggal), d.dari, d.ke, Number(d.jumlah)
  ]]);
  sh.getRange(idx + 1, 7).setValue(d.catatan || '');
  return { ok: true, init: getInit_() };
}

function getRiwayat_(p) {
  const bulan = p.bulan, tahun = p.tahun;
  const read = (name, cols) => {
    const sh = sheet_(name), n = sh.getLastRow() - 1;
    return n > 0 ? sh.getRange(2, 1, n, cols).getValues() : [];
  };
  const inMonth = v => { const s = fmtDate_(v); return bulan ? s.substring(0, 7) === bulan : tahun ? s.substring(0, 4) === String(tahun) : true; };
  const trx = read('Transaksi', 11).filter(r => inMonth(r[1])).map(r => ({
    id: r[0], tanggal: fmtDate_(r[1]), jenis: r[2], kategori: r[3], sub: r[4], kelompok: r[5],
    jumlah: r[6], rekening: r[7], inputter: r[8], catatan: r[9]
  }));
  const trf = read('Transfer', 8).filter(r => inMonth(r[1])).map(r => ({
    id: r[0], tanggal: fmtDate_(r[1]), dari: r[2], ke: r[3], jumlah: r[4], inputter: r[5], catatan: r[6]
  }));
  const desc = (a, b) => (a.tanggal < b.tanggal ? 1 : -1);
  return { transaksi: trx.sort(desc), transfer: trf.sort(desc) };
}

// ===== BUDGET & KATEGORI =====
function keluarCats_() {
  const out = [];
  masterRows_().forEach(r => { if (r[0] === 'Keluar' && out.indexOf(r[1]) < 0) out.push(r[1]); });
  return out;
}

function migrateMaster_(sh) {
  sh.getRange(1, 5).setValue('Status').setFontWeight('bold').setBackground('#d9ead3');
  const n = sh.getLastRow() - 1;
  if (n < 1) return;
  const st = sh.getRange(2, 5, n, 1);
  st.setValues(st.getValues().map(r => [r[0] || 'Aktif']));
}

function getBudget_() {
  const sh = sheet_('Budget'), n = sh.getLastRow() - 1, out = {};
  if (n > 0) sh.getRange(2, 1, n, 2).getValues().forEach(r => { out[r[0]] = Number(r[1]) || 0; });
  return out;
}

function sanitizeSubMap_(raw) {
  if (!raw || typeof raw !== 'object' || Array.isArray(raw)) return null;
  const clean = {};
  Object.keys(raw).forEach(sub => {
    const entry = raw[sub];
    if (entry && typeof entry === 'object' && !Array.isArray(entry) && Array.isArray(entry.items)) {
      const items = entry.items
        .map(it => ({
          nama: String((it && it.nama) || '').trim().substring(0, 60),
          nilai: Number(it && it.nilai) || 0
        }))
        .filter(it => it.nama || it.nilai > 0);
      if (items.length) clean[sub] = { items: items };
    } else {
      const val = Number(entry) || 0;
      if (val > 0) clean[sub] = val;
    }
  });
  return Object.keys(clean).length ? clean : null;
}

function getSubBudget_() {
  const sh = sheet_('Budget'), n = sh.getLastRow() - 1, out = {};
  if (n < 1 || sh.getLastColumn() < 3) return out;
  sh.getRange(2, 1, n, 3).getValues().forEach(r => {
    const kat = String(r[0] || '').trim();
    if (!kat || !r[2]) return;
    try {
      const clean = sanitizeSubMap_(JSON.parse(String(r[2])));
      if (clean) out[kat] = clean;
    } catch (e) {}
  });
  return out;
}

function saveBudget_(d) {
  const sh = sheet_('Budget'), n = sh.getLastRow() - 1;
  if (n < 1) throw new Error('Sheet Budget kosong. Jalankan setupSheets()');
  if (sh.getLastColumn() < 3 || !sh.getRange(1, 3).getValue()) {
    sh.getRange(1, 3).setValue('Detail Sub').setFontWeight('bold');
  }
  const rng = sh.getRange(2, 1, n, 3), vals = rng.getValues(), b = d.budget || {}, sb = d.subBudget;
  const hasSub = sb && typeof sb === 'object';
  vals.forEach(r => {
    if (r[0] in b) {
      const v = b[r[0]];
      if (v === '' || v === null) r[1] = '';
      else if (Number(v) >= 0) r[1] = Number(v);
      else throw new Error('Nominal budget tidak valid: ' + r[0]);
    }
    if (hasSub && (r[0] in sb || r[0] in b)) {
      const clean = sanitizeSubMap_(sb[r[0]]);
      r[2] = clean ? JSON.stringify(clean) : '';
    }
  });
  rng.setValues(vals);
  return { ok: true, budget: getBudget_(), subBudget: getSubBudget_() };
}

function addSub_(d) {
  const sh = sheet_('Master'), rows = masterRows_();
  const kat = String(d.kategori || '').trim(), sub = String(d.sub || '').trim();
  const induk = rows.filter(r => r[1] === kat);
  if (!induk.length) throw new Error('Kategori tidak ditemukan');
  if (!sub || sub.length > 40) throw new Error('Nama sub-kategori wajib diisi (maksimal 40 karakter)');
  const jenis = induk[0][0];
  const kel = jenis === 'Masuk' ? 'Pemasukan' : d.kelompok;
  if (jenis === 'Keluar' && ['Kebutuhan', 'Keinginan'].indexOf(kel) < 0) throw new Error('Kelompok harus Kebutuhan atau Keinginan');
  const idx = rows.findIndex(r => r[1] === kat && String(r[2]).toLowerCase() === sub.toLowerCase());
  if (idx >= 0) {
    if ((rows[idx][4] || 'Aktif') === 'Aktif') throw new Error('Sub-kategori "' + sub + '" sudah ada');
    sh.getRange(idx + 2, 4, 1, 2).setValues([[kel, 'Aktif']]);
  } else {
    sh.appendRow([jenis, kat, sub, kel, 'Aktif']);
  }
  return { ok: true, init: getInit_() };
}

function setSub_(d) {
  const sh = sheet_('Master'), rows = masterRows_();
  const idx = rows.findIndex(r => r[1] === d.kategori && r[2] === d.sub);
  if (idx < 0) throw new Error('Sub-kategori tidak ditemukan');
  const r = rows[idx], cur = r[4] || 'Aktif';
  const kel = d.kelompok || r[3], st = d.status || cur;
  if (r[0] === 'Keluar' && ['Kebutuhan', 'Keinginan', 'Lainnya'].indexOf(kel) < 0) throw new Error('Kelompok tidak valid');
  if (['Aktif', 'Sembunyi'].indexOf(st) < 0) throw new Error('Status tidak valid');
  if (st === 'Sembunyi' && cur === 'Aktif') {
    const aktif = rows.filter(x => x[1] === d.kategori && (x[4] || 'Aktif') === 'Aktif').length;
    if (aktif <= 1) throw new Error('Minimal satu sub-kategori aktif per kategori');
  }
  sh.getRange(idx + 2, 4, 1, 2).setValues([[kel, st]]);
  return { ok: true, init: getInit_() };
}

// ===== DATA DASHBOARD PER PERIODE =====
function readAll_(name, cols) {
  const sh = sheet_(name), n = sh.getLastRow() - 1;
  return n > 0 ? sh.getRange(2, 1, n, cols).getValues().filter(r => r[1]) : [];
}
function addMonth_(k, n) {
  const d = new Date(Number(k.substring(0, 4)), Number(k.substring(5)) - 1 + n, 1);
  const m = d.getMonth() + 1;
  return d.getFullYear() + '-' + (m < 10 ? '0' : '') + m;
}
function monthRange_(from, to) {
  const out = [];
  let k = from;
  while (k <= to && out.length < 600) { out.push(k); k = addMonth_(k, 1); }
  return out;
}
function monthsBetween_(a, b) {
  return (Number(b.substring(0, 4)) - Number(a.substring(0, 4))) * 12 + Number(b.substring(5)) - Number(a.substring(5)) + 1;
}

function getDashboard_(p) {
  const tz = CONFIG.TZ, mk = v => Utilities.formatDate(new Date(v), tz, 'yyyy-MM');
  const mode = ['bulan', 'tahun', 'semua'].indexOf(p.mode) >= 0 ? p.mode : 'bulan';
  const now = mk(new Date()), bulan = p.bulan || now, tahun = String(p.tahun || now.substring(0, 4));
  const inP = k => mode === 'bulan' ? k === bulan : mode === 'tahun' ? k.substring(0, 4) === tahun : true;

  const mr = masterRows_(), master = {}, cats = [];
  mr.forEach(r => {
    master[r[0] + '|' + r[1] + '|' + r[2]] = r[3];
    if (r[0] === 'Keluar' && cats.indexOf(r[1]) < 0) cats.push(r[1]);
  });
  const budget = getBudget_();
  const trx = readAll_('Transaksi', 11), trf = readAll_('Transfer', 8);

  const arus = {}, kel = { Kebutuhan: 0, Keinginan: 0, Lainnya: 0 }, kat = {}, who = {}, daily = {}, keluarRows = [];
  let masuk = 0, keluar = 0, firstKey = null, lastKey = null;
  trx.forEach(r => {
    const k = mk(r[1]), j = r[2], amt = Number(r[6]) || 0;
    const a = arus[k] || (arus[k] = { bulan: k, masuk: 0, keluar: 0 });
    if (j === 'Masuk') a.masuk += amt; else if (j === 'Keluar') a.keluar += amt;
    if (!firstKey || k < firstKey) firstKey = k;
    if (!lastKey || k > lastKey) lastKey = k;
    if (!inP(k)) return;
    if (j === 'Masuk') { masuk += amt; return; }
    if (j !== 'Keluar') return;
    keluar += amt;
    const g = master['Keluar|' + r[3] + '|' + r[4]] || 'Lainnya';
    kel[g] = (kel[g] || 0) + amt;
    kat[r[3]] = (kat[r[3]] || 0) + amt;
    who[r[8]] = (who[r[8]] || 0) + amt;
    keluarRows.push(r);
    if (mode === 'bulan') {
      const dd = Number(Utilities.formatDate(new Date(r[1]), tz, 'd'));
      daily[dd] = (daily[dd] || 0) + amt;
    }
  });

  let setor = 0;
  trf.forEach(r => {
    if (!inP(mk(r[1]))) return;
    const amt = Number(r[4]) || 0;
    if (r[3] === 'Tabungan' || r[3] === 'Saving') setor += amt;
    if (r[2] === 'Tabungan' || r[2] === 'Saving') setor -= amt;
  });

  const months = mode === 'bulan' ? 1
    : mode === 'tahun' ? (tahun === now.substring(0, 4) ? Number(now.substring(5)) : 12)
    : (firstKey ? monthsBetween_(firstKey, lastKey > now ? lastKey : now) : 1);

  let from, to;
  if (mode === 'bulan') { to = bulan; from = addMonth_(bulan, -5); }
  else if (mode === 'tahun') { from = tahun + '-01'; to = tahun + '-12'; }
  else { from = firstKey || now; to = lastKey && lastKey > now ? lastKey : now; }
  const arusKas = monthRange_(from, to).map(k => arus[k] || { bulan: k, masuk: 0, keluar: 0 });

  let prev = null;
  if (mode === 'bulan') prev = arus[addMonth_(bulan, -1)] || { masuk: 0, keluar: 0 };
  else if (mode === 'tahun') {
    const py = String(Number(tahun) - 1);
    prev = { masuk: 0, keluar: 0 };
    Object.keys(arus).forEach(k => { if (k.substring(0, 4) === py) { prev.masuk += arus[k].masuk; prev.keluar += arus[k].keluar; } });
  }

  let harian = null;
  if (mode === 'bulan') {
    const dim = new Date(Number(bulan.substring(0, 4)), Number(bulan.substring(5)), 0).getDate();
    const upto = bulan === now ? Number(Utilities.formatDate(new Date(), tz, 'd')) : dim;
    let cum = 0;
    const data = [];
    for (let i = 1; i <= upto; i++) { cum += daily[i] || 0; data.push({ hari: i, kumulatif: cum }); }
    harian = { hariDalamBulan: dim, data: data };
  }

  const kategori = cats.map(c => {
    const b = (budget[c] || 0) * months, rl = kat[c] || 0;
    return { kategori: c, realisasi: rl, budget: b, persen: b > 0 ? rl / b : null };
  });
  const totalBudget = cats.reduce((t, c) => t + (budget[c] || 0), 0) * months;
  const top = keluarRows.sort((a, b) => b[6] - a[6]).slice(0, 5).map(r => ({
    tanggal: fmtDate_(r[1]), kategori: r[3], sub: r[4], jumlah: r[6], rekening: r[7], inputter: r[8], catatan: r[9]
  }));

  const init = getInit_();
  const rekening = init.rekening;
  const aset = init.aset;
  const saldoLikuid = rekening.reduce((t, r) => t + (Number(r.saldo) || 0), 0);

  return {
    mode: mode, bulan: bulan, tahun: tahun, jumlahBulan: months,
    masuk: masuk, keluar: keluar, selisih: masuk - keluar, prev: prev,
    saldoTotal: saldoLikuid,
    saldoKekayaan: saldoLikuid + (Number(aset.total) || 0),
    rekening: rekening,
    aset: aset,
    kelompok: { Kebutuhan: kel.Kebutuhan, Keinginan: kel.Keinginan, Tabungan: setor, Lainnya: kel.Lainnya },
    arusKas: arusKas, kategori: kategori, totalBudget: totalBudget,
    tabungan: { target: (budget['Target Tabungan'] || 0) * months, tercapai: setor },
    perInputter: who, top5: top, harian: harian
  };
}