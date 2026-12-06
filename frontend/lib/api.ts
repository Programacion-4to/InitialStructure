// Cliente HTTP del backend. Todas las llamadas a la API pasan por acá.

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export type Categoria = "economico" | "confort" | "premium";
export type EstadoViaje = "pendiente" | "asignado" | "en_curso" | "finalizado" | "cancelado" | "sin_conductor";

export type Pasajero = { id: number; nombre: string; email: string; telefono: string };
export type MetodoPago = { id: number; pasajero_id: number; tipo: string; ultimos_digitos: string | null };
export type Conductor = {
  id: number;
  nombre: string;
  licencia: string;
  calificacion_promedio: number;
  disponible: boolean;
};
export type Tarifa = { id: number; categoria: Categoria; precio_base: number; precio_por_km: number };
export type Cargo = { id: number; monto: number; motivo: string };
export type Viaje = {
  id: number;
  pasajero_id: number;
  pasajero: string;
  conductor_id: number | null;
  conductor: string | null;
  vehiculo_id: number | null;
  metodo_pago_id: number;
  categoria: Categoria;
  origen: string;
  destino: string;
  distancia_km: number;
  fecha_solicitud: string;
  fecha_inicio: string | null;
  fecha_fin: string | null;
  estado: EstadoViaje;
  tarifa_final: number;
  cargos?: Cargo[];   // lo agregan en la Práctica 3
};

export type CrearPasajero = Pick<Pasajero, "nombre" | "email" | "telefono">;
export type CrearConductor = Pick<Conductor, "nombre" | "licencia">;
export type SolicitarViaje = Pick<
  Viaje,
  "pasajero_id" | "metodo_pago_id" | "categoria" | "origen" | "destino" | "distancia_km"
>;
export type AccionViaje = "asignar" | "iniciar" | "finalizar" | "cancelar";

type ErrorFastApi = {
  message?: string;
  detail?: string | { loc?: (string | number)[]; msg: string }[];
};

function mensajeDeLaApi(status: number, metodo: string, ruta: string, datos: ErrorFastApi | null): string {
  // Errores del backend (AppError): { error, message }
  if (datos?.message) return datos.message;

  // Errores de validación de Pydantic (422): { detail: [{ loc, msg }] }
  if (Array.isArray(datos?.detail)) {
    return datos.detail.map((d) => `${d.loc?.filter((x) => x !== "body").join(".") ?? ""}: ${d.msg}`).join(" · ");
  }

  if (status === 404 || status === 405) {
    return `El backend no tiene ${metodo} ${ruta.split("?")[0]} (¿falta implementar el endpoint?).`;
  }
  return typeof datos?.detail === "string" ? datos.detail : `Error ${status}`;
}

async function pedir<T>(metodo: string, ruta: string, body?: unknown): Promise<T> {
  let res: Response;
  try {
    res = await fetch(`${API_URL}${ruta}`, {
      method: metodo,
      headers: body === undefined ? undefined : { "Content-Type": "application/json" },
      body: body === undefined ? undefined : JSON.stringify(body),
      cache: "no-store",
    });
  } catch {
    throw new Error(`No se pudo conectar con el backend (${API_URL}). ¿Está levantado?`);
  }

  const texto = await res.text();
  let datos: unknown = null;
  try {
    datos = texto ? JSON.parse(texto) : null;
  } catch {
    datos = null;
  }
  if (!res.ok) throw new Error(mensajeDeLaApi(res.status, metodo, ruta, datos as ErrorFastApi | null));
  return datos as T;
}

export const api = {
  pasajeros: () => pedir<Pasajero[]>("GET", "/api/pasajeros/"),
  crearPasajero: (datos: CrearPasajero) => pedir<Pasajero>("POST", "/api/pasajeros/", datos),
  metodosPago: (pasajeroId: number) => pedir<MetodoPago[]>("GET", `/api/pasajeros/${pasajeroId}/metodos-pago`),

  conductores: () => pedir<Conductor[]>("GET", "/api/conductores/"),
  crearConductor: (datos: CrearConductor) => pedir<Conductor>("POST", "/api/conductores/", datos),

  tarifas: () => pedir<Tarifa[]>("GET", "/api/tarifas/"),

  viajes: (estado?: string) => pedir<Viaje[]>("GET", `/api/viajes/${estado ? `?estado=${estado}` : ""}`),
  solicitarViaje: (datos: SolicitarViaje) => pedir<Viaje>("POST", "/api/viajes/", datos),
  accionViaje: (id: number, accion: AccionViaje) => pedir<Viaje>("POST", `/api/viajes/${id}/${accion}`),
};

export function mensajeDeError(e: unknown): string {
  return e instanceof Error ? e.message : "Error inesperado";
}
