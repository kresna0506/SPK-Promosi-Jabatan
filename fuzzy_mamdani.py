"""
Modul Fuzzy Mamdani untuk Sistem Penentuan Promosi Jabatan Karyawan.
Implementasi lengkap: Fuzzifikasi, Rule Base, Inferensi, Agregasi, Defuzzifikasi.
"""
import numpy as np

# ============================================================
# 1. DEFINISI MEMBERSHIP FUNCTIONS (Triangular & Trapezoidal)
# ============================================================

def trimf(x, params):
    """Triangular membership function."""
    a, b, c = params
    return np.maximum(0, np.minimum((x - a) / max((b - a), 1e-10),
                                     (c - x) / max((c - b), 1e-10)))

def trapmf(x, params):
    """Trapezoidal membership function."""
    a, b, c, d = params
    return np.maximum(0, np.minimum(
        np.minimum((x - a) / max((b - a), 1e-10), 1),
        (d - x) / max((d - c), 1e-10)
    ))

# ============================================================
# 2. PARAMETER MEMBERSHIP FUNCTIONS
# ============================================================

MF_PARAMS = {
    'age': {
        'Muda':   [20, 20, 32],
        'Sedang': [28, 37, 47],
        'Tua':    [43, 60, 60],
    },
    'avg_training_score': {
        'Rendah': [0, 0, 45],
        'Sedang': [35, 55, 75],
        'Tinggi': [65, 100, 100],
    },
    'previous_year_rating': {
        'Buruk':  [1, 1, 2.5],
        'Cukup':  [2, 3, 4],
        'Baik':   [3.5, 5, 5],
    },
    'length_of_service': {
        'Baru':      [1, 1, 8],
        'Menengah':  [5, 13, 22],
        'Lama':      [18, 40, 40],
    },
    'no_of_trainings': {
        'Sedikit': [1, 1, 3],
        'Cukup':   [2, 4, 6],
        'Banyak':  [5, 10, 10],
    },
}

MF_OUTPUT = {
    'promosi': {
        'Rendah':  [0, 0, 35],
        'Sedang':  [25, 50, 75],
        'Tinggi':  [65, 100, 100],
    }
}

KRITERIA_LABELS = {
    'age': 'Usia (Age)',
    'avg_training_score': 'Skor Training',
    'previous_year_rating': 'Rating Kinerja',
    'length_of_service': 'Lama Bekerja (Tahun)',
    'no_of_trainings': 'Jumlah Training',
}

KRITERIA_RANGES = {
    'age': (20, 60),
    'avg_training_score': (0, 100),
    'previous_year_rating': (1.0, 5.0),
    'length_of_service': (1, 40),
    'no_of_trainings': (1, 10),
}

# ============================================================
# 3. FUZZIFIKASI
# ============================================================

def fuzzifikasi(inputs: dict) -> dict:
    """
    Mengubah nilai crisp menjadi derajat keanggotaan fuzzy.
    inputs: dict {nama_kriteria: nilai_crisp}
    return: dict {nama_kriteria: {set_fuzzy: derajat}}
    """
    result = {}
    for key, value in inputs.items():
        if key not in MF_PARAMS:
            continue
        result[key] = {}
        for set_name, params in MF_PARAMS[key].items():
            x = np.array([float(value)])
            degree = float(trimf(x, params)[0])
            result[key][set_name] = round(degree, 4)
    return result

# ============================================================
# 4. RULE BASE (10 Aturan)
# ============================================================

RULES = [
    {
        'id': 1,
        'desc': 'IF Rating Baik AND Training Tinggi THEN Promosi Tinggi',
        'conditions': {'previous_year_rating': 'Baik', 'avg_training_score': 'Tinggi'},
        'output': 'Tinggi',
    },
    {
        'id': 2,
        'desc': 'IF Rating Cukup AND Training Sedang THEN Promosi Sedang',
        'conditions': {'previous_year_rating': 'Cukup', 'avg_training_score': 'Sedang'},
        'output': 'Sedang',
    },
    {
        'id': 3,
        'desc': 'IF Rating Buruk THEN Promosi Rendah',
        'conditions': {'previous_year_rating': 'Buruk'},
        'output': 'Rendah',
    },
    {
        'id': 4,
        'desc': 'IF Age Tua AND Rating Baik THEN Promosi Sedang',
        'conditions': {'age': 'Tua', 'previous_year_rating': 'Baik'},
        'output': 'Sedang',
    },
    {
        'id': 5,
        'desc': 'IF Age Muda AND Training Tinggi THEN Promosi Tinggi',
        'conditions': {'age': 'Muda', 'avg_training_score': 'Tinggi'},
        'output': 'Tinggi',
    },
    {
        'id': 6,
        'desc': 'IF Training Rendah THEN Promosi Rendah',
        'conditions': {'avg_training_score': 'Rendah'},
        'output': 'Rendah',
    },
    {
        'id': 7,
        'desc': 'IF Age Sedang AND Rating Cukup THEN Promosi Sedang',
        'conditions': {'age': 'Sedang', 'previous_year_rating': 'Cukup'},
        'output': 'Sedang',
    },
    {
        'id': 8,
        'desc': 'IF Age Tua AND Training Rendah THEN Promosi Rendah',
        'conditions': {'age': 'Tua', 'avg_training_score': 'Rendah'},
        'output': 'Rendah',
    },
    {
        'id': 9,
        'desc': 'IF Rating Baik AND Training Sedang THEN Promosi Tinggi',
        'conditions': {'previous_year_rating': 'Baik', 'avg_training_score': 'Sedang'},
        'output': 'Tinggi',
    },
    {
        'id': 10,
        'desc': 'IF Age Muda AND Rating Cukup THEN Promosi Sedang',
        'conditions': {'age': 'Muda', 'previous_year_rating': 'Cukup'},
        'output': 'Sedang',
    },
]

# ============================================================
# 5. INFERENSI (MIN) & AGREGASI (MAX)
# ============================================================

def inferensi(fuzzy_values: dict) -> list:
    """
    Evaluasi setiap rule menggunakan operator MIN (AND).
    Return list of (rule_id, desc, firing_strength, output_set).
    """
    results = []
    for rule in RULES:
        strengths = []
        for var, fset in rule['conditions'].items():
            if var in fuzzy_values and fset in fuzzy_values[var]:
                strengths.append(fuzzy_values[var][fset])
            else:
                strengths.append(0.0)
        firing = min(strengths)  # Operator AND = MIN
        results.append({
            'id': rule['id'],
            'desc': rule['desc'],
            'firing_strength': round(firing, 4),
            'output': rule['output'],
        })
    return results


def agregasi(rule_results: list) -> dict:
    """
    Agregasi output menggunakan operator MAX per output set.
    Return dict {output_set: max_firing_strength}.
    """
    agg = {'Rendah': 0.0, 'Sedang': 0.0, 'Tinggi': 0.0}
    for r in rule_results:
        out = r['output']
        agg[out] = max(agg[out], r['firing_strength'])
    return {k: round(v, 4) for k, v in agg.items()}

# ============================================================
# 6. DEFUZZIFIKASI (Centroid / Center of Gravity)
# ============================================================

def defuzzifikasi(aggregated: dict, resolution=500) -> float:
    """
    Defuzzifikasi menggunakan metode Centroid.
    Menggabungkan output fuzzy sets yang sudah di-clip lalu hitung centroid.
    """
    x = np.linspace(0, 100, resolution)
    combined = np.zeros(resolution)

    for set_name, strength in aggregated.items():
        if strength > 0:
            mf = trimf(x, MF_OUTPUT['promosi'][set_name])
            clipped = np.minimum(mf, strength)
            combined = np.maximum(combined, clipped)

    # Centroid
    if np.sum(combined) == 0:
        return 0.0
    centroid = np.sum(x * combined) / np.sum(combined)
    return round(float(centroid), 2)


def get_kategori(score: float) -> str:
    """Tentukan kategori berdasarkan skor defuzzifikasi."""
    if score >= 65:
        return "Layak Dipromosikan"
    elif score >= 35:
        return "Dipertimbangkan"
    else:
        return "Tidak Layak"

# ============================================================
# 7. FUNGSI UTAMA: Hitung skor untuk satu karyawan
# ============================================================

def hitung_skor_karyawan(inputs: dict) -> dict:
    """
    Pipeline lengkap Fuzzy Mamdani untuk satu karyawan.
    inputs: dict {nama_kriteria: nilai_crisp}
    return: dict dengan semua detail perhitungan
    """
    fuzz_vals = fuzzifikasi(inputs)
    rule_results = inferensi(fuzz_vals)
    agg = agregasi(rule_results)
    score = defuzzifikasi(agg)
    kategori = get_kategori(score)

    return {
        'inputs': inputs,
        'fuzzifikasi': fuzz_vals,
        'rule_results': rule_results,
        'agregasi': agg,
        'score': score,
        'kategori': kategori,
    }


def hitung_batch(df, bobot=None) -> list:
    """
    Hitung skor Fuzzy Mamdani untuk seluruh dataframe.
    bobot: optional dict untuk adjust bobot (tidak dipakai langsung di Mamdani,
           tapi bisa digunakan sebagai pengali akhir).
    """
    results = []
    kriteria_cols = ['age', 'avg_training_score', 'previous_year_rating',
                     'length_of_service', 'no_of_trainings']

    for idx, row in df.iterrows():
        inputs = {}
        for col in kriteria_cols:
            val = row[col]
            if val is None or (isinstance(val, float) and np.isnan(val)):
                # Default values for missing data
                defaults = {
                    'age': 30, 'avg_training_score': 50,
                    'previous_year_rating': 3.0, 'length_of_service': 5,
                    'no_of_trainings': 2
                }
                val = defaults.get(col, 0)
            inputs[col] = float(val)

        fuzz_vals = fuzzifikasi(inputs)
        rule_results = inferensi(fuzz_vals)
        agg = agregasi(rule_results)
        score = defuzzifikasi(agg)

        # Apply bobot (weight multiplier) if provided
        if bobot:
            weighted_score = 0
            total_w = sum(bobot.values())
            # Normalize and weight
            for k, w in bobot.items():
                if k in fuzz_vals:
                    max_deg = max(fuzz_vals[k].values()) if fuzz_vals[k] else 0
                    weighted_score += max_deg * (w / total_w)
            # Blend: 70% fuzzy score + 30% weighted score
            score = round(score * 0.7 + weighted_score * 100 * 0.3, 2)

        kategori = get_kategori(score)
        results.append({
            'employee_id': row.get('employee_id', idx),
            'department': row.get('department', ''),
            'age': row.get('age', 0),
            'avg_training_score': row.get('avg_training_score', 0),
            'previous_year_rating': row.get('previous_year_rating', 0),
            'length_of_service': row.get('length_of_service', 0),
            'no_of_trainings': row.get('no_of_trainings', 0),
            'skor_kelayakan': score,
            'kategori': kategori,
        })

    return results
