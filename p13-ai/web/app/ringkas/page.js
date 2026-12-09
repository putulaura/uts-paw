"use client";

import { useState, useRef } from "react";

// TODO 3: textarea, tombol Ringkas (mati saat memuat), teks status dengan perkiraan waktu,
//         tombol Batalkan (AbortController), hasil berlabel "Dibuat AI" yang bisa diedit, pesan galat untuk 502
export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [hasil, setHasil] = useState("");
  const [kategori, setKategori] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const controller = useRef(null);

  async function ringkas() {
    setLoading(true);
    setError("");
    setHasil("");
    setKategori("");

    controller.current = new AbortController();

    try {
      const response = await fetch("http://127.0.0.1:8001/ringkas", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ teks }),
        signal: controller.current.signal,
      });

      const data = await response.json();

      if (!response.ok) {
        if (response.status === 502) {
          throw new Error(
            "Layanan AI gagal menghasilkan ringkasan. Silakan coba lagi.",
          );
        }

        throw new Error(data.detail?.[0]?.msg || "Terjadi kesalahan.");
      }

      setHasil(data.poin.join("\n"));
      setKategori(data.kategori);
    } catch (err) {
      if (err.name === "AbortError") {
        setError("Proses ringkasan dibatalkan.");
      } else {
        setError(err.message || "Tidak dapat terhubung ke server.");
      }
    } finally {
      setLoading(false);
      controller.current = null;
    }
  }

  function batalkan() {
    if (controller.current) {
      controller.current.abort();
    }
  }

  return (
    <main style={{ maxWidth: "700px", margin: "40px auto", padding: "20px" }}>
      <h1>Ringkas Resep Nusantara</h1>

      <label>Masukkan teks resep:</label>

      <textarea
        value={teks}
        onChange={(e) => setTeks(e.target.value)}
        maxLength={4100}
        placeholder="Tuliskan informasi resep di sini..."
        rows={8}
        style={{ width: "100%", padding: "10px", marginTop: "10px" }}
      />

      <p>{teks.length} / 4100</p>

      <button onClick={ringkas} disabled={loading || teks.length < 50}>
        {loading ? "Memproses..." : "Ringkas"}
      </button>

      {loading && (
        <div>
          <p>AI sedang memproses ringkasan. Perkiraan waktu 10–30 detik.</p>
          <button onClick={batalkan}>Batalkan</button>
        </div>
      )}

      {error && <p style={{ color: "red" }}>{error}</p>}

      {hasil !== "" && (
        <section style={{ marginTop: "20px" }}>
          <h2>Dibuat AI</h2>

          <label>Hasil ringkasan (bisa diedit):</label>

          <textarea
            value={hasil}
            onChange={(e) => setHasil(e.target.value)}
            rows={5}
            style={{ width: "100%", padding: "10px" }}
          />

          <p>Kategori: {kategori}</p>
        </section>
      )}
    </main>
  );
}
