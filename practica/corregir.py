"""
Autocorrección de los 3 endpoints de práctica.

Uso (con el backend levantado):
    python practica/corregir.py

Prueba cada criterio de PRACTICA.md contra la API y muestra cuántos cumple cada endpoint.
Crea datos de prueba en la base. Se puede correr las veces que quieran.
"""
import json
import random
import sys
import time
import urllib.error
import urllib.request

API = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000").rstrip("/")
VERDE, ROJO, FIN = "\033[32m", "\033[31m", "\033[0m"
if sys.platform == "win32":
    import os
    os.system("")  # habilita los colores en la consola de Windows
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass

resultados = []
ACTIVOS = ("pendiente", "asignado", "en_curso")


def llamar(metodo, ruta, body=None):
    datos = None if body is None else json.dumps(body).encode()
    pedido = urllib.request.Request(f"{API}{ruta}", data=datos, method=metodo,
                                    headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(pedido, timeout=10) as r:
            status, texto = r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        status, texto = e.code, e.read().decode()
    except Exception as e:  # noqa: BLE001
        return 0, {"message": str(e)}
    try:
        return status, json.loads(texto) if texto else None
    except ValueError:
        return status, None


class Falla(Exception):
    pass


def esperar(respuesta, status):
    codigo, cuerpo = respuesta
    if codigo != status:
        mensaje = cuerpo.get("message") if isinstance(cuerpo, dict) else None
        raise Falla(f"esperaba {status}, devolvió {codigo}" + (f" ({mensaje})" if mensaje else ""))
    if status == 404 and not (isinstance(cuerpo, dict) and cuerpo.get("message")):
        raise Falla("404 sin 'message': la ruta no existe en el backend")
    return cuerpo


def chequear(condicion, detalle):
    if not condicion:
        raise Falla(detalle)


def caso(endpoint, descripcion):
    def decorador(fn):
        try:
            fn()
            ok, detalle = True, ""
        except Falla as e:
            ok, detalle = False, str(e)
        except Exception as e:  # noqa: BLE001
            ok, detalle = False, f"{type(e).__name__}: {e}"
        resultados.append((endpoint, ok))
        marca = f"{VERDE}✔{FIN}" if ok else f"{ROJO}✘{FIN}"
        print(f"  {marca} {descripcion}" + ("" if ok else f"  -> {detalle}"))
        return fn
    return decorador


def iguales(a, b):
    return a is not None and abs(float(a) - float(b)) < 0.005


def cerrar_viaje(viaje):
    """Saca un viaje de los estados activos usando los endpoints que ya vienen resueltos."""
    vid = viaje["id"]
    if viaje["estado"] == "pendiente":
        _, viaje = llamar("POST", f"/api/viajes/{vid}/asignar")
    if viaje and viaje.get("estado") == "asignado":
        _, viaje = llamar("POST", f"/api/viajes/{vid}/iniciar")
    if viaje and viaje.get("estado") == "en_curso":
        llamar("POST", f"/api/viajes/{vid}/finalizar")


def liberar(pasajero_id):
    _, viajes = llamar("GET", "/api/viajes/")
    for v in viajes or []:
        if v["pasajero_id"] == pasajero_id and v["estado"] in ACTIVOS:
            cerrar_viaje(v)


# ---------------------------------------------------------------------------
codigo, tarifas = llamar("GET", "/api/tarifas/")
if codigo != 200:
    print(f"No se pudo conectar con el backend en {API} (o faltan las tablas: corran tables.sql).")
    sys.exit(1)
tarifa = {t["categoria"]: t for t in tarifas}
sufijo = f"{int(time.time()) % 100000}{random.randint(10, 99)}"
estado = {}

# Pasajeros de ejemplo con método de pago propio: 1 (métodos 1 y 2) y 4 (método 5)
liberar(1)
liberar(4)

# ---------------------------------------------------------------------------
print("\n1) POST /api/conductores/")
E1 = "1. Alta de conductor"


@caso(E1, "Crea un conductor válido (201)")
def _():
    j = esperar(llamar("POST", "/api/conductores/", {"nombre": "Sofía Paz", "licencia": f"C{sufijo}"}), 201)
    chequear(isinstance(j, dict) and j.get("id"), "la respuesta no trae id")
    chequear(j.get("nombre") == "Sofía Paz" and j.get("licencia") == f"C{sufijo}", f"datos incorrectos: {j}")
    estado["conductor"] = j


@caso(E1, "Arranca disponible y con calificación 0")
def _():
    chequear("conductor" in estado, "no se creó en el caso anterior")
    j = estado["conductor"]
    chequear(j.get("disponible") is True, f"disponible = {j.get('disponible')}")
    chequear(iguales(j.get("calificacion_promedio"), 0), f"calificacion_promedio = {j.get('calificacion_promedio')}")


@caso(E1, "Queda guardado (GET /api/conductores/{id})")
def _():
    chequear("conductor" in estado, "no se creó en el caso anterior")
    j = esperar(llamar("GET", f"/api/conductores/{estado['conductor']['id']}"), 200)
    chequear(j["licencia"] == estado["conductor"]["licencia"], "no coincide la licencia guardada")


@caso(E1, "Guarda la licencia en mayúsculas, sin espacios ni guiones")
def _():
    j = esperar(llamar("POST", "/api/conductores/", {"nombre": "Tomás Ruiz", "licencia": f" d-{sufijo} 9 "}), 201)
    esperado = f"D{sufijo}9"
    chequear(j.get("licencia") == esperado, f"esperaba '{esperado}', devolvió '{j.get('licencia')}'")


@caso(E1, "Licencia repetida -> 409")
def _():
    esperar(llamar("POST", "/api/conductores/", {"nombre": "Otro", "licencia": "B1234567"}), 409)


@caso(E1, "Licencia repetida escrita distinto (b-1234567) -> 409")
def _():
    esperar(llamar("POST", "/api/conductores/", {"nombre": "Otro", "licencia": "b-1234567"}), 409)


@caso(E1, "Validaciones del schema: nombre corto, licencia corta o faltante -> 422")
def _():
    esperar(llamar("POST", "/api/conductores/", {"nombre": "A", "licencia": f"Z{sufijo}"}), 422)
    esperar(llamar("POST", "/api/conductores/", {"nombre": "Ana Gómez", "licencia": "Z12"}), 422)
    esperar(llamar("POST", "/api/conductores/", {"nombre": "Ana Gómez"}), 422)


# ---------------------------------------------------------------------------
print("\n2) POST /api/viajes/")
E2 = "2. Solicitar viaje"


def pedir_viaje(pasajero_id=1, metodo_pago_id=1, categoria="economico", km=10, origen="Palermo", destino="Centro"):
    return llamar("POST", "/api/viajes/", {
        "pasajero_id": pasajero_id, "metodo_pago_id": metodo_pago_id, "categoria": categoria,
        "origen": origen, "destino": destino, "distancia_km": km})


def tarifa_esperada(categoria, km):
    t = tarifa[categoria]
    return t["precio_base"] + t["precio_por_km"] * min(km, 20) + t["precio_por_km"] / 2 * max(km - 20, 0)


@caso(E2, "Crea un viaje válido (201, pendiente, sin conductor)")
def _():
    j = esperar(pedir_viaje(km=10), 201)
    chequear(j.get("id") and j.get("estado") == "pendiente", f"falta id o el estado no es pendiente: {j.get('estado')}")
    chequear(j.get("conductor_id") is None, "no tendría que tener conductor todavía")
    estado["viaje"] = j


@caso(E2, "Tarifa hasta 20 km: base + precio_por_km x km")
def _():
    chequear("viaje" in estado, "no se creó el viaje")
    esperado = tarifa_esperada("economico", 10)
    chequear(iguales(estado["viaje"].get("tarifa_final"), esperado),
             f"esperaba {esperado}, devolvió {estado['viaje'].get('tarifa_final')}")


@caso(E2, "Queda guardado (GET /api/viajes/{id})")
def _():
    chequear("viaje" in estado, "no se creó el viaje")
    j = esperar(llamar("GET", f"/api/viajes/{estado['viaje']['id']}"), 200)
    chequear(j["origen"] == "Palermo" and j["estado"] == "pendiente", f"datos incorrectos: {j}")


@caso(E2, "Pasajero con un viaje activo -> 409")
def _():
    chequear("viaje" in estado, "necesita el caso 'Crea un viaje válido'")
    esperar(pedir_viaje(km=3), 409)


liberar(1)


@caso(E2, "Tarifa de más de 20 km (los km extra a mitad de precio)")
def _():
    j = esperar(pedir_viaje(categoria="confort", km=32), 201)
    esperado = tarifa_esperada("confort", 32)
    chequear(iguales(j.get("tarifa_final"), esperado), f"esperaba {esperado}, devolvió {j.get('tarifa_final')}")


liberar(1)


@caso(E2, "Tarifa con km con decimales (12.5 km)")
def _():
    j = esperar(pedir_viaje(pasajero_id=4, metodo_pago_id=5, km=12.5), 201)
    esperado = tarifa_esperada("economico", 12.5)
    chequear(iguales(j.get("tarifa_final"), esperado), f"esperaba {esperado}, devolvió {j.get('tarifa_final')}")


liberar(4)


@caso(E2, "Método de pago de otro pasajero -> 400")
def _():
    esperar(pedir_viaje(metodo_pago_id=3), 400)


@caso(E2, "Origen igual al destino (sin importar mayúsculas) -> 400")
def _():
    esperar(pedir_viaje(origen="Palermo", destino=" palermo "), 400)


@caso(E2, "Pasajero inexistente -> 404")
def _():
    esperar(pedir_viaje(pasajero_id=999999), 404)


@caso(E2, "Método de pago inexistente -> 404")
def _():
    esperar(pedir_viaje(metodo_pago_id=999999), 404)


@caso(E2, "Validaciones del schema: categoría inválida, distancia 0 o > 200 -> 422")
def _():
    esperar(pedir_viaje(categoria="lujo"), 422)
    esperar(pedir_viaje(km=0), 422)
    esperar(pedir_viaje(km=250), 422)
    esperar(pedir_viaje(origen="A"), 422)


liberar(1)

# ---------------------------------------------------------------------------
print("\n3) POST /api/viajes/{id}/cancelar")
E3 = "3. Cancelar viaje"


def viaje_pendiente(categoria="economico"):
    """Un viaje pendiente nuevo (si el endpoint 2 anda) o uno pendiente que ya exista en la base."""
    liberar(1)
    codigo, j = pedir_viaje(categoria=categoria, km=5)
    if codigo == 201:
        return j
    _, viajes = llamar("GET", "/api/viajes/?estado=pendiente")
    if viajes:
        return viajes[0]
    raise Falla("no hay viajes pendientes para probar (el endpoint 2 no anda y no quedan pendientes en la base)")


@caso(E3, "Cancela un viaje pendiente (200, cancelado, sin cargos)")
def _():
    v = viaje_pendiente()
    j = esperar(llamar("POST", f"/api/viajes/{v['id']}/cancelar"), 200)
    chequear(j.get("estado") == "cancelado", f"estado: {j.get('estado')}")
    chequear(j.get("cargos") == [], f"no tendría que tener cargos: {j.get('cargos')}")
    estado["cancelado"] = j


@caso(E3, "Queda cancelado en la base (GET /api/viajes/{id})")
def _():
    chequear("cancelado" in estado, "no se pudo cancelar en el caso anterior")
    j = esperar(llamar("GET", f"/api/viajes/{estado['cancelado']['id']}"), 200)
    chequear(j["estado"] == "cancelado", f"estado guardado: {j['estado']}")


@caso(E3, "Cancelar dos veces -> 409")
def _():
    chequear("cancelado" in estado, "no se pudo cancelar en el caso anterior")
    esperar(llamar("POST", f"/api/viajes/{estado['cancelado']['id']}/cancelar"), 409)


@caso(E3, "Cancelar un viaje asignado genera un cargo de $500")
def _():
    v = viaje_pendiente()
    asignado = esperar(llamar("POST", f"/api/viajes/{v['id']}/asignar"), 200)
    chequear(asignado["estado"] == "asignado", "no hay conductor disponible para probar (asignar devolvió sin_conductor)")
    estado["asignado"] = asignado
    j = esperar(llamar("POST", f"/api/viajes/{v['id']}/cancelar"), 200)
    chequear(j.get("estado") == "cancelado", f"estado: {j.get('estado')}")
    cargos = j.get("cargos") or []
    chequear(len(cargos) == 1 and iguales(cargos[0].get("monto"), 500), f"cargos: {cargos}")


@caso(E3, "El cargo trae id, monto y motivo, y queda guardado (GET /api/viajes/{id})")
def _():
    chequear("asignado" in estado, "no se pudo probar en el caso anterior")
    j = esperar(llamar("GET", f"/api/viajes/{estado['asignado']['id']}"), 200)
    cargos = j.get("cargos") or []
    chequear(len(cargos) == 1, f"cargos guardados: {cargos}")
    c = cargos[0]
    chequear(isinstance(c.get("id"), int), f"el cargo no trae id: {c}")
    chequear(c.get("motivo") == "Penalidad por cancelación tardía", f"motivo: {c.get('motivo')}")


@caso(E3, "Al cancelar un asignado, el conductor vuelve a estar disponible")
def _():
    chequear("asignado" in estado, "no se pudo probar en el caso anterior")
    j = esperar(llamar("GET", f"/api/conductores/{estado['asignado']['conductor_id']}"), 200)
    chequear(j.get("disponible") is True, "el conductor sigue no disponible")


@caso(E3, "Cancelar un viaje en curso -> 409")
def _():
    v = viaje_pendiente()
    a = esperar(llamar("POST", f"/api/viajes/{v['id']}/asignar"), 200)
    chequear(a["estado"] == "asignado", "no hay conductor disponible para probar")
    esperar(llamar("POST", f"/api/viajes/{v['id']}/iniciar"), 200)
    try:
        esperar(llamar("POST", f"/api/viajes/{v['id']}/cancelar"), 409)
    finally:
        llamar("POST", f"/api/viajes/{v['id']}/finalizar")


@caso(E3, "Cancelar un viaje finalizado -> 409")
def _():
    _, viajes = llamar("GET", "/api/viajes/?estado=finalizado")
    chequear(viajes, "no hay viajes finalizados en la base")
    esperar(llamar("POST", f"/api/viajes/{viajes[0]['id']}/cancelar"), 409)


@caso(E3, "Viaje inexistente -> 404")
def _():
    esperar(llamar("POST", "/api/viajes/999999/cancelar"), 404)


liberar(1)

# ---------------------------------------------------------------------------
print("\nResumen")
totales = {}
for endpoint, ok in resultados:
    hechos, total = totales.get(endpoint, (0, 0))
    totales[endpoint] = (hechos + (1 if ok else 0), total + 1)
for endpoint, (hechos, total) in totales.items():
    print(f"  {endpoint:<24} {hechos}/{total}")
print(f"  {'TOTAL':<24} {sum(1 for _, ok in resultados if ok)}/{len(resultados)}\n")
