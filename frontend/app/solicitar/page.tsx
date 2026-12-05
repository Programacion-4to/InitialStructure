"use client";

import { useRouter } from "next/navigation";
import { FormEvent, useEffect, useState } from "react";
import Aviso from "@/components/Aviso";
import { api, Categoria, MetodoPago, mensajeDeError, Pasajero, Tarifa } from "@/lib/api";
import { formatoPesos, NOMBRE_CATEGORIA, NOMBRE_PAGO } from "@/lib/formato";

export default function SolicitarViajePage() {
  const router = useRouter();
  const [pasajeros, setPasajeros] = useState<Pasajero[]>([]);
  const [tarifas, setTarifas] = useState<Tarifa[]>([]);
  const [metodos, setMetodos] = useState<MetodoPago[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [enviando, setEnviando] = useState(false);

  const [pasajeroId, setPasajeroId] = useState("");
  const [metodoPagoId, setMetodoPagoId] = useState("");
  const [categoria, setCategoria] = useState<Categoria>("economico");
  const [origen, setOrigen] = useState("");
  const [destino, setDestino] = useState("");
  const [km, setKm] = useState("");

  useEffect(() => {
    Promise.all([api.pasajeros(), api.tarifas()])
      .then(([ps, ts]) => {
        setPasajeros(ps);
        setTarifas(ts);
      })
      .catch((e) => setError(mensajeDeError(e)));
  }, []);

  // Al elegir pasajero se cargan SUS métodos de pago
  useEffect(() => {
    setMetodoPagoId("");
    if (!pasajeroId) {
      setMetodos([]);
      return;
    }
    api.metodosPago(Number(pasajeroId)).then(setMetodos).catch((e) => setError(mensajeDeError(e)));
  }, [pasajeroId]);

  async function solicitar(e: FormEvent) {
    e.preventDefault();
    setError(null);
    setEnviando(true);
    try {
      await api.solicitarViaje({
        pasajero_id: Number(pasajeroId),
        metodo_pago_id: Number(metodoPagoId),
        categoria,
        origen,
        destino,
        distancia_km: Number(km),
      });
      router.push("/");
    } catch (e) {
      setError(mensajeDeError(e));
      setEnviando(false);
    }
  }

  return (
    <>
      <h1>Solicitar viaje</h1>
      <p className="practica">Práctica 2: este formulario llama a POST /api/viajes/.</p>
      {error && <Aviso tipo="error">{error}</Aviso>}

      <form className="panel" onSubmit={solicitar}>
        <div className="campos">
          <label>
            Pasajero
            <select value={pasajeroId} onChange={(e) => setPasajeroId(e.target.value)} required>
              <option value="">Elegir…</option>
              {pasajeros.map((p) => (
                <option key={p.id} value={p.id}>
                  {p.nombre}
                </option>
              ))}
            </select>
          </label>
          <label>
            Método de pago
            <select value={metodoPagoId} onChange={(e) => setMetodoPagoId(e.target.value)} required>
              <option value="">{pasajeroId ? (metodos.length ? "Elegir…" : "No tiene métodos de pago") : "Elegí un pasajero"}</option>
              {metodos.map((m) => (
                <option key={m.id} value={m.id}>
                  {NOMBRE_PAGO[m.tipo] ?? m.tipo}
                  {m.ultimos_digitos ? ` ···· ${m.ultimos_digitos}` : ""}
                </option>
              ))}
            </select>
          </label>
          <label>
            Categoría
            <select value={categoria} onChange={(e) => setCategoria(e.target.value as Categoria)}>
              {tarifas.map((t) => (
                <option key={t.id} value={t.categoria}>
                  {NOMBRE_CATEGORIA[t.categoria]} ({formatoPesos(t.precio_base)} + {formatoPesos(t.precio_por_km)}/km)
                </option>
              ))}
            </select>
          </label>
          <label>
            Origen
            <input value={origen} onChange={(e) => setOrigen(e.target.value)} />
          </label>
          <label>
            Destino
            <input value={destino} onChange={(e) => setDestino(e.target.value)} />
          </label>
          <label>
            Distancia (km)
            <input type="number" step="0.1" value={km} onChange={(e) => setKm(e.target.value)} required />
          </label>
        </div>
        <div className="acciones">
          <button type="submit" disabled={enviando}>
            {enviando ? "Solicitando…" : "Solicitar viaje"}
          </button>
          <button type="button" className="secundario" onClick={() => router.push("/")}>
            Volver
          </button>
        </div>
      </form>
    </>
  );
}
