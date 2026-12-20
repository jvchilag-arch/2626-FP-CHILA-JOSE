# Semana 4 - Sistema de gestión de restaurante con POO

**Estudiante:** Jose Victor Chila Gonzalez

## Descripción

Sistema de consola que organiza un catálogo de platos y bebidas y un registro de clientes. Se utiliza programación orientada a objetos y módulos separados; el ejemplo corresponde a un restaurante y no replica el sistema de biblioteca del docente.

## Estructura

```text
Semana 4 POO/
├── README.md
└── restaurante_app/
    ├── modelos/
    │   ├── cliente.py
    │   └── producto.py
    ├── servicios/
    │   └── restaurante.py
    └── main.py
```

- `modelos/producto.py`: define productos con nombre, categoría y precio.
- `modelos/cliente.py`: define clientes con nombre y teléfono.
- `servicios/restaurante.py`: administra las listas de productos y clientes y muestra sus registros.
- `main.py`: crea el restaurante, registra objetos de ejemplo y ejecuta la presentación en consola.

## Ejecución

Desde esta carpeta:

```bash
python restaurante_app/main.py
```

## Reflexión

Modularizar permite que cada archivo tenga una responsabilidad clara. Así, los modelos describen los datos del dominio y el servicio administra las operaciones, lo que facilita entender, mantener y ampliar el programa sin concentrar toda la lógica en un solo archivo.
