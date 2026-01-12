from classes import PokemonAPI, BigQueryUploader

if __name__ == "__main__":
    # Descargar 100 Pokémon
    api = PokemonAPI()
    datos = api.descargar()

    # Subir datos a BigQuery
    if not datos:
        print("No se recibieron datos para insertar en BigQuery")
    else:
        uploader = BigQueryUploader(
            project_id="p1422-477909", 
            dataset="SANDBOX_POKEMON", 
            table_id="pokemon_raw"
            )
        uploader.subir(datos)