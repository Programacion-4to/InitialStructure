# Importa todos los models para que SQLAlchemy conozca las relaciones entre tablas.
from src.db.models.cargo_model import Cargo  # noqa: F401
from src.db.models.conductores_model import Conductores  # noqa: F401
from src.db.models.metodo_pago_model import MetodoPago  # noqa: F401
from src.db.models.pasajero_model import Pasajero  # noqa: F401
from src.db.models.tarifa_model import Tarifa  # noqa: F401
from src.db.models.vehiculo_model import Vehiculo  # noqa: F401
from src.db.models.viaje_model import Viaje  # noqa: F401
