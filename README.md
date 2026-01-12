# Prueba técnica – Pokémon API

## Descripción
Script en Python que descarga los primeros 100 Pokémon desde la API pública
y los almacena en BigQuery siguiendo un modelo RAW → INTEGRATION.

## Estructura
- api_scripts/: scripts Python
- sql/: transformaciones SQL idempotentes

## Flujo
1. run.py descarga los datos y los inserta en SANDBOX_pokemon.pokemon_raw
2. transform.sql consolida los datos en INTEGRATION.integration_prueba_tecnica

## Notas
- La tabla SANDBOX es histórica y está particionada por fecha
- La tabla de integración es idempotente