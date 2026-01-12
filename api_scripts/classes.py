import requests
from google.cloud import bigquery
from datetime import datetime, timezone

class PokemonAPI:
    """Clase para descargar datos de la API de Pokémon"""

    BASE_URL = "https://pokeapi.co/api/v2/pokemon/"

    def __init__(self, limit=100):
        self.limit = limit

    def descargar(self):
        """Descarga los primeros 'limit' Pokémon"""
        pokemons = []
        execution_date = datetime.now(timezone.utc).isoformat()
        
        for i in range(1, self.limit + 1):
            try:
                response = requests.get(f"{self.BASE_URL}{i}/", timeout=5)
                response.raise_for_status()  # Lanza excepción si hay error HTTP
                data = response.json()
                
                pokemons.append({
                    "id": data["id"],
                    "name": data["name"],
                    "height": data["height"],
                    "weight": data["weight"],
                    "execution_date": execution_date
                })
            
            except requests.RequestException as e:
                # Captura errores de red, timeout o status code != 200
                print(f"Error al descargar Pokémon {i}: {e}")
                continue  # Continúa con el siguiente Pokémon
    
        print(f"Descargados {len(pokemons)} Pokémon de {self.limit} solicitados.")
        return pokemons

class BigQueryUploader:
    """Clase para subir datos a BigQuery"""

    def __init__(self, project_id: str, dataset: str, table_id: str):
        self.client = bigquery.Client(project=project_id)
        self.table_id = f"{project_id}.{dataset}.{table_id}"

    def subir(self, datos: list[dict]):
        """Sube los datos a BigQuery"""
        errors = self.client.insert_rows_json(self.table_id, datos)
        if errors:
            print("Errores al subir:", errors)
        else:
            print(f"Subidos {len(datos)} registros a {self.table_id}")