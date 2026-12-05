"use client";

import { FormEvent, useCallback, useEffect, useState } from "react";
import Aviso from "@/components/Aviso";
import { api, mensajeDeError, Pasajero } from "@/lib/api";

const VACIO = { nombre: "", email: "", telefono: "" };

export default function PasajerosPage() {
  const [pasajeros, setPasajeros] = useState<Pasajero[]>([]);
  const [form, setForm] = useState(VACIO);
  const [error, setError] = useState<string | null>(null);
  const [ok, setOk] = useState<string | null>(null);

  const cargar = useCallback(async () => {
    try {
      setPasajeros(await api.pasajeros());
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
    try {
      const creado = await api.crearPasajero(form);
      setOk(`Pasajero "${creado.nombre}" creado con id ${creado.id}.`);
      setForm(VACIO);
      await cargar();
    } catch (e) {
      setError(mensajeDeError(e));
    }
  }

  return (
    <>
      <h1>Pasajeros</h1>
      <p className="practica">Ejemplo resuelto: POST /api/pasajeros/ ya está hecho en todas las capas.</p>

      {error && <Aviso tipo="error">{error}</Aviso>}
      {ok && <Aviso tipo="ok">{ok}</Aviso>}

      <form className="panel" onSubmit={guardar}>
        <div className="campos">
          <label>
            Nombre
            <input value={form.nombre} onChange={(e) => setForm({ ...form, nombre: e.target.value })} />
          </label>
          <label>
            Email
            <input value={form.email} onChange={(e) => setForm({ ...form, email: e.target.value })} />
          </label>
          <label>
            Teléfono
            <input value={form.telefono} onChange={(e) => setForm({ ...form, telefono: e.target.value })} />
          </label>
        </div>
        <div className="acciones">
          <button type="submit">Agregar pasajero</button>
        </div>
      </form>

      <h2>Listado</h2>
      <div className="tabla-contenedor">
        <table>
          <thead>
            <tr>
              <th>#</th>
              <th>Nombre</th>
              <th>Email</th>
              <th>Teléfono</th>
            </tr>
          </thead>
          <tbody>
            {pasajeros.map((p) => (
              <tr key={p.id}>
                <td>{p.id}</td>
                <td>{p.nombre}</td>
                <td>{p.email}</td>
                <td>{p.telefono}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </>
  );
}
