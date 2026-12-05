const pesos = new Intl.NumberFormat("es-AR", { style: "currency", currency: "ARS" });

export function formatoPesos(valor: number): string {
  return pesos.format(valor);
}

export function formatoFechaHora(valor: string | null): string {
  if (!valor) return "-";
  return new Date(valor).toLocaleString("es-AR", { dateStyle: "short", timeStyle: "short" });
}

export const NOMBRE_CATEGORIA: Record<string, string> = {
  economico: "Económico",
  confort: "Confort",
  premium: "Premium",
};

export const NOMBRE_PAGO: Record<string, string> = {
  tarjeta_credito: "Tarjeta de crédito",
  tarjeta_debito: "Tarjeta de débito",
  efectivo: "Efectivo",
  billetera_virtual: "Billetera virtual",
};
