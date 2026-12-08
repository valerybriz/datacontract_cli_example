# datacontract_cli_example

Ejemplo de [Data Contract CLI](https://cli.datacontract.com) con datos de parques y estaciones de Ecobici en la Ciudad de México.

Los datos viven en `data/cdmx.duckdb`. Hay dos tablas:

| Tabla | Contenido |
| --- | --- |
| `parks` | Parques, con alcaldía, colonia, latitud, longitud, superficie y año de apertura |
| `ecobici` | Estaciones de Ecobici, con código, dirección, latitud, longitud, número de anclajes y estado |

Son datos de ejemplo de lugares conocidos, no un catálogo oficial.

## Requisitos
  
- [uv](https://docs.astral.sh/uv/) para instalar las dependencias

## Instalación
  
```bash
uv sync
uv tool install 'datacontract-cli[duckdb]'
```
  
  
## Ver las tablas

`scripts/preview_tables.py` tiene una sola función, `preview_table()`

```bash
python3 scripts/preview_tables.py
# o
python3 scripts/preview_tables.py ecobici --limit 5
```

Sin argumentos muestra las dos tablas.

## Contratos

Los contratos siguen el [Open Data Contract Standard](https://bitol-io.github.io/open-data-contract-standard/) y apuntan a `data/cdmx.duckdb`.  
Ejecuta el CLI desde la raíz del repositorio: las rutas se resuelven desde el directorio de trabajo.

| Archivo | Qué comprueba |
| --- | --- |
| `src/datacontract_cli_example/parks.odcs.yaml` | La tabla `parks` y que cada parque esté en la Ciudad de México |
| `src/datacontract_cli_example/ecobici.odcs.yaml` | La tabla `ecobici` y que cada estación esté en la Ciudad de México |
| `src/datacontract_cli_example/ecobici_guatemala.odcs.yaml` | La misma tabla `ecobici`, pero con el recuadro geográfico de la Ciudad de Guatemala |


## Probar los contratos

```bash
datacontract test src/datacontract_cli_example/parks.odcs.yaml
datacontract test src/datacontract_cli_example/ecobici.odcs.yaml
datacontract test src/datacontract_cli_example/ecobici_guatemala.odcs.yaml
```

`lint` solo revisa que el YAML sea un contrato válido.  
`test` compara el contrato con las filas de la tabla.  
   
