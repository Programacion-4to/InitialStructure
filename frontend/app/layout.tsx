import type { Metadata } from "next";
import Link from "next/link";
import "./globals.css";

export const metadata: Metadata = {
  title: "UBER - Práctica",
  description: "Práctica para el examen: front conectado a la API de UBER",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="es">
      <body>
        <header className="barra">
          <div className="contenedor barra-interior">
            <span className="marca">UBER · Práctica</span>
            <nav>
              <Link href="/">Viajes</Link>
              <Link href="/solicitar">Solicitar viaje</Link>
              <Link href="/conductores">Conductores</Link>
              <Link href="/pasajeros">Pasajeros</Link>
            </nav>
          </div>
        </header>
        <main className="contenedor">{children}</main>
      </body>
    </html>
  );
}
