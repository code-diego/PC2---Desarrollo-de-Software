# PC2 — Patrones de Diseño Creacionales en MetroHub

> **Enunciado:** Defina cada uno de los patrones creacionales vistos en clase, explique su uso con ejemplos del proyecto e implemente por lo menos 2 de los 5.  
> **Referencia:** https://github.com/ZapDos7/design-patterns-examples  
> **Repositorio PC2:** https://github.com/code-diego/PC2---Desarrollo-de-Software  
> **Autor:** Diego Torres Picho — 20204113B  
> **Entregable:** Manuscrito -> [PC2-Patrones_de_Diseo_Creacionales.pdf](./PC2-Patrones_de_Diseo_Creacionales.pdf)
> 

---

## Definición de los 5 Patrones Creacionales

Los patrones creacionales abstraen el proceso de instanciación de objetos. Permiten que el sistema sea independiente de cómo se crean, componen y representan sus objetos.

### 1. Singleton
Garantiza que una clase tenga **una sola instancia** en todo el ciclo de vida de la aplicación y provee un punto de acceso global a ella.  
**Ejemplo en MetroHub:** `database.py` — el motor de base de datos (`engine`) y la fábrica de sesiones (`SessionLocal`) son instancias únicas a nivel de módulo que se importan globalmente por todos los routers.

### 2. Factory Method
Define una interfaz para crear un objeto, pero deja que las **subclases o funciones especializadas** decidan qué clase instanciar.  
**Ejemplo en MetroHub:** `ruta_service.crear_ruta()`, `chofer_service.crear_chofer()` — cada función de servicio encapsula la creación del objeto ORM correspondiente, aislando al router de los detalles de construcción.

### 3. Abstract Factory
Provee una interfaz para crear **familias de objetos relacionados** sin especificar sus clases concretas. Garantiza que los productos creados sean compatibles entre sí.  
**Implementación nueva (PC2):** `backend/app/factories/informe_factory.py` — `InformeChoferFactory` e `InformeRutaFactory` producen cada una un par de productos (`resumen` + `detalle`) específicos para su entidad.

### 4. Builder
Separa la **construcción de un objeto complejo** de su representación final, permitiendo que el mismo proceso de construcción produzca distintas representaciones. Se implementa con pasos encadenados (interfaz fluida).  
**Implementación nueva (PC2):** `frontend/src/builders/FiltroGrillaBuilder.js` — construye paso a paso el objeto de parámetros de consulta que se envía a la API de horarios.

### 5. Prototype
Crea nuevos objetos **copiando (clonando) una instancia existente** en lugar de instanciar desde cero. Útil cuando la inicialización es costosa o cuando se requieren objetos con estructura similar.  
**Implementación nueva (PC2):** `backend/app/patterns/ruta_prototype.py` — `RutaPrototipo` clona una ruta existente para crear una nueva conservando tipo, horarios y frecuencia.

---

## Patrones Implícitos Previos (detectados en el proyecto)

| Patrón | Archivo | Descripción |
|--------|---------|-------------|
| **Singleton** | `backend/app/database.py` | `engine`, `SessionLocal` y `Base` son instancias únicas de módulo |
| **Singleton** | `backend/app/services/auth_service.py` | `pwd_context = CryptContext(...)` instancia única del contexto bcrypt |
| **Factory Method** | `backend/app/database.py` | `get_db()` — factory de sesiones con ciclo de vida gestionado |
| **Factory Method** | `backend/app/services/ruta_service.py` | `crear_ruta()` — crea instancias `Ruta` desde esquema Pydantic |
| **Factory Method** | `backend/app/services/chofer_service.py` | `crear_chofer()` — ídem para `Chofer` |
| **Builder** (implícito) | `backend/app/routers/horarios.py` | `crear_asignacion()` — construye una asignación en 5 pasos secuenciales validados |

---

## Nuevos Patrones Implementados (PC2)

### Patrón 1 — Prototype (`RutaPrototipo`)

**Archivo:** `backend/app/patterns/ruta_prototype.py`  
**Endpoint nuevo:** `POST /api/rutas/{id}/clonar`

```python
# Uso desde el endpoint:
prototipo = RutaPrototipo(ruta_original)
datos_clonados = prototipo.clonar("R99", "Ruta Norte Express")
nueva_ruta = ruta_service.crear_ruta(db, RutaCrear(**datos_clonados))
```

El prototipo conserva `tipo`, `hora_inicio`, `hora_fin` y `frecuencia_min` de la ruta original. Solo se cambian el código y el nombre.

---

### Patrón 2 — Abstract Factory (`InformeFactory`)

**Archivos:** `backend/app/factories/informe_factory.py` + `backend/app/routers/informes.py`  
**Endpoints nuevos:** `GET /api/informes/chofer/{id}` y `GET /api/informes/ruta/{id}`

```
InformeFactory (ABC)
├── InformeChoferFactory → crear_resumen(chofer) + crear_detalle(chofer)
└── InformeRutaFactory   → crear_resumen(ruta)   + crear_detalle(ruta)
```

Cada factory produce exactamente dos productos de su familia. El cliente (router) trabaja solo con la interfaz abstracta.

---

### Patrón 3 — Builder (`FiltroGrillaBuilder`)

**Archivo:** `frontend/src/builders/FiltroGrillaBuilder.js`  
**Integrado en:** `frontend/src/pages/Grilla.jsx`

```js
// Antes (ad-hoc):
const params = new URLSearchParams();
if (fecha)  params.set("fecha",   fecha);
if (rutaId) params.set("ruta_id", rutaId);

// Después (Builder con interfaz fluida):
const filtro = new FiltroGrillaBuilder()
  .conFecha(fecha)
  .conRuta(rutaId)
  .build();
const params = new URLSearchParams(filtro);
```

---

## Estructura de archivos nuevos (PC2)

```
backend/app/
├── patterns/
│   ├── __init__.py
│   └── ruta_prototype.py       ← Patrón Prototype
├── factories/
│   ├── __init__.py
│   └── informe_factory.py      ← Patrón Abstract Factory
└── routers/
    └── informes.py             ← Endpoints del Abstract Factory

frontend/src/
└── builders/
    └── FiltroGrillaBuilder.js  ← Patrón Builder
```

---

## Verificación de endpoints nuevos

```bash
# Prototype — clonar ruta existente
POST /api/rutas/1/clonar
{ "nuevo_codigo": "R99", "nuevo_nombre": "Ruta Clonada" }

# Abstract Factory — informe de chofer
GET /api/informes/chofer/1

# Abstract Factory — informe de ruta
GET /api/informes/ruta/1
```

---

Universidad Nacional de Ingeniería · Diseño de Software 2026-1 · Prof. Manuel Quispe Torres
