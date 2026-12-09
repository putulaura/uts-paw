import { useEffect, useState } from "react";
import { KoleksiContext } from "./koleksiContext.js";

const API = "http://127.0.0.1:8000";

export function KoleksiProvider({ children }) {
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function muat() {
      try {
        const res = await fetch(`${API}/item`);
        if (!res.ok) throw new Error("Gagal memuat data resep");
        setItems(await res.json());
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    muat();
  }, []);

  const tambah = async (item) => {
    const res = await fetch(`${API}/item`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(item),
    });

    if (!res.ok) throw new Error("Gagal menambahkan resep");

    const data = await res.json();
    setItems((lama) => [...lama, data]);
  };

  const hapus = async (id) => {
    const res = await fetch(`${API}/item/${id}`, {
      method: "DELETE",
    });

    if (!res.ok) throw new Error("Gagal menghapus resep");

    setItems((lama) => lama.filter((item) => item.id !== id));
  };

  return (
    <KoleksiContext.Provider value={{ items, loading, error, tambah, hapus }}>
      {children}
    </KoleksiContext.Provider>
  );
}
