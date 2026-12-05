"use client";

import { FormEvent, useCallback, useEffect, useState } from "react";
import Aviso from "@/components/Aviso";
import { api, Conductor, mensajeDeError } from "@/lib/api";

export default function ConductoresPage() {
  const [conductores, setConductores] = useState<Conductor[]>([]);
  const [nombre, setNombre] = useState("");
  const [licencia, setLicencia] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [ok, setOk] = useState<string | null>(null);
  const [enviando, setEnviando] = useState(false);

  const cargar = useCallback(async () => {
    try {
      setConductores(await api.conductores());
    } catch (e) {
      setError(mensajeDeError(e));
    }
  }, []);

  useEffect(() => {
    cargar();
  }, [cargar]);

  async function guardar(e: FormEvent) {
    e.preventDefault();
    setError(null);
    setOk(null);
    setEnviando(true);
    try {
      const creado = await api.crearConductor({ nombre, licencia });
      setOk(`Conductor "${creado.nombre}" creado con la licencia ${creado.licencia}.`);
      setNombre("");
      setLicencia("");
      await cargar();
    } catch (e) {
      setError(mensajeDeError(e));
    } finally {
      setEnviando(false);
    }
  }

  return (
    <>
      <h1>Conductores</h1>
      <p className="practica">Práctica 1: este formulario llama a POST /api/conductores/.</p>

      {error && <Aviso tipo="error">{error}</Aviso>}
      {ok && <Aviso tipo="ok">{ok}</Aviso>}

      <form className="panel" onSubmit={guardar}>
        <div className="campos">
          <label>
            Nombre
            <input value={nombre} onChange={(e) => setNombre(e.target.value)} />
          </label>
          <label>
            Licencia
            <input value={licencia} onChange={(e) => setLicencia(e.target.value)} placeholder="B1234567" />
          </label>
        </div>
        <div className="acciones">
          <button type="submit" disabled={enviando}>
            {enviando ? "Guardando…" : "Agregar conductor"}
          </button>
        </div>
      </form>

      <h2>Listado</h2>
      <div className="tabla-contenedor">
        <table>
          <thead>
            <tr>
              <th>#</th>
              <th>Nombre</th>
              <th>Licencia</th>
              <th className="numero">Calificación</th>
              <th>Disponible</th>
            </tr>
          </thead>
          <tbody>
            {conductores.map((c) => (
              <tr key={c.id}>
                <td>{c.id}</td>
                <td>{c.nombre}</td>
                <td>{c.licencia}</td>
                <td className="numero">{c.calificacion_promedio.toFixed(2)}</td>
                <td>{c.disponible ? "Sí" : "No"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </>
  );
}
