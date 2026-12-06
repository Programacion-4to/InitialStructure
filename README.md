# UBER — Práctica para el examen

Esta rama es una versión **chica y simplificada del proyecto UBER**, armada igual que el examen:
backend en FastAPI + SQLAlchemy + PostgreSQL (misma estructura que InitialStructure) y un frontend
en Next.js **ya conectado** a la API. Todo funciona menos **tres endpoints**, que son los que tienen
que completar. Cuando estén bien, los van a ver andando en el frontend.

```
pasajeros 1 ── N metodos_pago
pasajeros 1 ── N viajes N ── 1 conductores 1 ── N vehiculos
viajes    1 ── N cargos
tarifas  (una por categoría: economico, confort, premium)
```

---

## 1. Preparar la base de datos (pgAdmin)

1. Abrir **pgAdmin** y conectarse al servidor local.
2. Clic derecho en **Databases → Create → Database…** y crear una base llamada **`uber_practica`**.
3. Clic derecho sobre `uber_practica` → **Query Tool**.
4. Abrir el archivo [`backend/src/db/tables.sql`](backend/src/db/tables.sql), copiar **todo** y pegarlo en el Query Tool.
5. Ejecutar con **F5** (o el botón ▶). Tiene que terminar sin errores.
6. Refrescar: en `uber_practica → Schemas → public → Tables` aparecen las 7 tablas con datos de ejemplo.

> Para **volver a empezar de cero**, ejecuten `tables.sql` de nuevo: borra y recrea todo.

## 2. Levantar el proyecto

Necesitan **Python 3.10+**, **Node.js 20+** y PostgreSQL.

| Sistema | Cómo |
|---|---|
| Windows | Clic derecho en **`iniciar.ps1` → Ejecutar con PowerShell**. O en una terminal: `powershell -ExecutionPolicy Bypass -File .\iniciar.ps1` |
| Mac / Linux | `./iniciar.sh` |

El script, la primera vez, crea `backend/.env`, el `venv`, hace `pip install` y `npm install`. Después
levanta las dos partes y abre el navegador:

| Qué | Dónde |
|---|---|
| Frontend | http://localhost:3000 |
| Swagger | http://localhost:8000/docs |

Si su usuario o contraseña de PostgreSQL no son `postgres` / `postgres`, cambien `DATABASE_URL` en
`backend/.env`. Si la ventana del backend dice **PROBLEMA CON LA BASE DE DATOS**, revisen el paso 1.

El backend se reinicia solo cada vez que guardan un archivo. Los errores aparecen en la ventana
**Backend - UBER**.

## 3. Qué ya está hecho

| Endpoint | |
|---|---|
| `GET /api/pasajeros/`, `GET /api/pasajeros/{id}` | |
| `GET /api/pasajeros/{id}/metodos-pago` | |
| `POST /api/pasajeros/` | **Ejemplo completo** en todas las capas (email único, normalizado) |
| `GET /api/conductores/`, `GET /api/conductores/{id}` | |
| `GET /api/tarifas/` | |
| `GET /api/viajes/` (`?estado=`), `GET /api/viajes/{id}` | |
| `POST /api/viajes/{id}/asignar` | **Ejemplo resuelto** (HU6): busca conductor disponible con vehículo de la categoría |
| `POST /api/viajes/{id}/iniciar` y `/finalizar` | **Ejemplos resueltos** (HU7): cambios de estado |

Los **models** están todos hechos (son las tablas de `tables.sql`). También están los DTOs de respuesta
`ConductoresResponseDTO` y `ViajeResponseDTO` con sus mappers, porque los usan los GET. Los errores se
lanzan en el service con las excepciones de `src/utils/errors.py`:

| Excepción | Respuesta |
|---|---|
| `BadRequestError` | 400 |
| `NotFoundError` | 404 |
| `ConflictError` | 409 |
| (los schemas, solos) | 422 |

## 4. Lo que tienen que hacer

Cada práctica es **una funcionalidad completa, de punta a punta**: schema, DTO, mapper, repository,
service y router. Busquen `PRÁCTICA 1`, `PRÁCTICA 2` y `PRÁCTICA 3` (y `TODO`) en `backend/src`.
Mientras no estén hechos, responden **501**.

Para guiarse, `POST /api/pasajeros/` está hecho completo en todas las capas: sigan el mismo recorrido.

```
schema (valida, 422) -> router -> DTO -> service (reglas, 400/404/409) -> repository (BD) -> model
                                                  service <- model ; mapper: model -> DTO de respuesta
```

---

### Práctica 1 — Alta de conductor (HU1)

> **Como** administrador, **quiero** registrar conductores, **para** que puedan tomar viajes.

`POST /api/conductores/` — pantalla **Conductores**

| Capa | Archivo | Qué hay que hacer |
|---|---|---|
| Schema | `schemas/conductores_schema.py` | `CreateConductoresSchema` con sus validaciones |
| DTO | `dtos/conductores_dto.py` | `CreateConductoresDTO` (la respuesta ya está: `ConductoresResponseDTO`) |
| Repository | `repositories/conductores_repository.py` | `get_by_licencia`, `create` |
| Service | `services/conductores_service.py` | `create` |
| Router | `routers/conductores_router.py` | `create_conductor` |

```json
{ "nombre": "Sofía Paz", "licencia": "c-4455667" }
```

- [ ] El schema valida (422): `nombre` de al menos 2 caracteres y `licencia` de 6 a 20; los dos obligatorios.
- [ ] La licencia se guarda **en mayúsculas, sin espacios ni guiones** (`c-4455667` → `C4455667`).
- [ ] La licencia es **única**. Si ya existe (aunque la escriban distinto) → **409**.
- [ ] El conductor arranca con `calificacion_promedio = 0` y `disponible = true`.
- [ ] Responde **201** con el conductor creado.

---

### Práctica 2 — Solicitar viaje (HU5)

> **Como** pasajero, **quiero** pedir un viaje indicando origen, destino y categoría, **para** ir a donde necesito.

`POST /api/viajes/` — pantalla **Solicitar viaje**

| Capa | Archivo | Qué hay que hacer |
|---|---|---|
| Schema | `schemas/viaje_schema.py` | `CreateViajeSchema` con sus validaciones |
| DTO | `dtos/viaje_dto.py` | `CreateViajeDTO` (la respuesta ya está: `ViajeResponseDTO`) |
| Repository | `repositories/viaje_repository.py` | `get_activo_de_pasajero`, `create` |
| Service | `services/viaje_service.py` | `create` (y el cálculo de la tarifa) |
| Router | `routers/viaje_router.py` | `solicitar_viaje` |

```json
{ "pasajero_id": 1, "metodo_pago_id": 1, "categoria": "confort",
  "origen": "Caballito", "destino": "Ezeiza", "distancia_km": 30 }
```

- [ ] El schema valida (422): `categoria` solo `economico`, `confort` o `premium`; `origen` y `destino`
      de al menos 2 caracteres; `distancia_km` mayor a 0 y hasta 200.
- [ ] Si el pasajero no existe → **404**.
- [ ] Si el método de pago no existe → **404**. Si existe pero **no es de ese pasajero** → **400**.
- [ ] El origen y el destino no pueden ser iguales (sin importar mayúsculas ni espacios) → **400**.
- [ ] Un pasajero no puede pedir un viaje si ya tiene otro **pendiente, asignado o en curso** → **409**.
- [ ] La tarifa se calcula con la tarifa de la categoría:
      `precio_base + precio_por_km × km`, pero **los km que pasan de 20 cuestan la mitad**.
      Ejemplo: confort (base 2.200, 550/km), 30 km → 2.200 + 20 × 550 + 10 × 275 = **15.950**.
- [ ] El viaje se crea en estado `pendiente`, sin conductor.
- [ ] Responde **201** con el viaje creado.

---

### Práctica 3 — Cancelar viaje con penalidad (HU12)

> **Como** pasajero, **quiero** cancelar un viaje, **para** no tener que hacerlo si cambio de planes.

`POST /api/viajes/{id}/cancelar` (sin body) — botón **Cancelar** en la pantalla **Viajes**

| Capa | Archivo | Qué hay que hacer |
|---|---|---|
| DTO | `dtos/viaje_dto.py` | `CargoResponseDTO` (id, monto, motivo) y el campo `cargos` en `ViajeResponseDTO` |
| Mapper | `mappers/viaje_mapper.py` | completar `cargos` en `to_viaje_response` |
| Repository | `repositories/viaje_repository.py` | `agregar_cargo` (sin commit) |
| Service | `services/viaje_service.py` | `cancelar` |
| Router | `routers/viaje_router.py` | `cancelar_viaje` |

> Cuando agreguen `cargos` al DTO, todos los viajes (también en los GET) van a mostrar sus cargos.

- [ ] Si el viaje no existe → **404**.
- [ ] Solo se cancelan viajes `pendiente` o `asignado`. Cualquier otro estado → **409**.
- [ ] Si estaba `asignado`:
  - se registra un **cargo de $500** con motivo `"Penalidad por cancelación tardía"` (tabla `cargos`);
  - el conductor vuelve a quedar **disponible**.
- [ ] Si estaba `pendiente`, no hay cargo.
- [ ] El viaje pasa a `cancelado`. **Todo se guarda junto, en un solo commit**.
- [ ] Responde **200** con el viaje actualizado; en `cargos` aparece cada cargo con `id`, `monto` y `motivo`.

---

## 5. ¿Cómo sé si está bien?

1. **Frontend:** usen las pantallas. Si algo falla, el mensaje del backend aparece arriba.
2. **Swagger** (`/docs`): prueben cada criterio del checklist, uno por uno, incluidos los errores.
3. **pgAdmin:** verifiquen con un `SELECT` que se guardó lo que tenía que guardarse
   (por ejemplo, que al cancelar un viaje asignado aparezca la fila en `cargos`).
4. **Autocorrección:** con el backend levantado, en otra terminal:

   ```
   python practica/corregir.py
   ```

   Prueba todos los criterios contra la API y les dice cuántos cumple cada práctica (y cuáles fallan).

## Reglas de la arquitectura (las mismas de siempre)

1. `routers` no tocan la BD.
2. `services` no tocan `Request` / `Response`: lanzan excepciones.
3. `repositories` no tienen lógica de negocio.
4. `models` no salen del repository / service.
5. `schemas` solo en routers.
6. Al cliente siempre va un DTO, nunca un Model.
