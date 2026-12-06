"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import Aviso from "@/components/Aviso";
import { AccionViaje, api, mensajeDeError, Viaje } from "@/lib/api";
import { formatoFechaHora, formatoPesos, NOMBRE_CATEGORIA } from "@/lib/formato";

const ESTADOS = ["", "pendiente", "asignado", "en_curso", "finalizado", "cancelado", "sin_conductor"];

// Qué acciones se pueden hacer según el estado del viaje
const ACCIONES: Record<string, { accion: AccionViaje; texto: string; clase: string }[]> = {
  pendiente: [
    { accion: "asignar", texto: "Asignar", clase: "secundario chico" },
    { accion: "cancelar", texto: "Cancelar", clase: "peligro chico" },
  ],
  asignado: [
    { accion: "iniciar", texto: "Iniciar", clase: "secundario chico" },
    { accion: "cancelar", texto: "Cancelar", clase: "peligro chico" },
  ],
  en_curso: [{ accion: "finalizar", texto: "Finalizar", clase: "secundario chico" }],
};

export default function ViajesPage() {
  const [viajes, setViajes] = useState<Viaje[]>([]);
  const [estado, setEstado] = useState("");
  const [cargando, setCargando] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [ok, setOk] = useState<string | null>(null);

  const cargar = useCallback(async () => {
    setCargando(true);
    try {
      setViajes(await api.viajes(estado || undefined));
    } catch (e) {
      setError(mensajeDeError(e));
    } finally {
      setCargando(false);
    }
  }, [estado]);

  useEffect(() => {
    cargar();
  }, [cargar]);

  async function ejecutar(viaje: Viaje, accion: AccionViaje) {
    setError(null);
    setOk(null);
    try {
      const v = await api.accionViaje(viaje.id, accion);
      const cargos = (v.cargos ?? []).reduce((suma, c) => suma + c.monto, 0);
      setOk(`Viaje #${v.id}: ahora está ${v.estado.replace("_", " ")}` + (cargos ? ` (cargos: ${formatoPesos(cargos)})` : "") + ".");
      await cargar();
    } catch (e) {
      setError(mensajeDeError(e));
    }
  }

  return (
    <>
      <div className="encabezado">
        <h1>Viajes</h1>
        <div className="filtros">
          <select value={estado} onChange={(e) => setEstado(e.target.value)} aria-label="Filtrar por estado">
            {ESTADOS.map((e) => (
              <option key={e} value={e}>
                {e ? e.replace("_", " ") : "Todos los estados"}
              </option>
            ))}
          </select>
          <Link className="boton" href="/solicitar">
            Solicitar viaje
          </Link>
        </div>
      </div>
      <p className="practica">Práctica 3: el botón Cancelar llama a POST /api/viajes/&#123;id&#125;/cancelar.</p>

      {error && <Aviso tipo="error">{error}</Aviso>}
      {ok && <Aviso tipo="ok">{ok}</Aviso>}

      <div className="tabla-contenedor">
        <table>
          <thead>
            <tr>
              <th>#</th>
              <th>Pasajero</th>
              <th>Recorrido</th>
              <th>Categoría</th>
              <th className="numero">Km</th>
              <th className="numero">Tarifa</th>
              <th>Conductor</th>
              <th>Estado</th>
              <th className="numero">Cargos</th>
              <th></th>
            </tr>
          </thead>
          <tbody>
            {viajes.map((v) => (
              <tr key={v.id}>
                <td>{v.id}</td>
                <td>
                  {v.pasajero}
                  <div className="sub">{formatoFechaHora(v.fecha_solicitud)}</div>
                </td>
                <td>
                  {v.origen} → {v.destino}
                </td>
                <td>{NOMBRE_CATEGORIA[v.categoria] ?? v.categoria}</td>
                <td className="numero">{v.distancia_km}</td>
                <td className="numero">{formatoPesos(v.tarifa_final)}</td>
                <td>{v.conductor ?? "-"}</td>
                <td>
                  <span className={`estado estado-${v.estado}`}>{v.estado.replace("_", " ")}</span>
                </td>
                <td className="numero">
                  {v.cargos?.length ? formatoPesos(v.cargos.reduce((s, c) => s + c.monto, 0)) : "-"}
                </td>
                <td>
                  <div className="botones">
                    {(ACCIONES[v.estado] ?? []).map((a) => (
                      <button key={a.accion} className={a.clase} onClick={() => ejecutar(v, a.accion)}>
                        {a.texto}
                      </button>
                    ))}
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {!cargando && viajes.length === 0 && <p className="vacio">No hay viajes.</p>}
        {cargando && <p className="vacio">Cargando…</p>}
      </div>
    </>
  );
}
