CREATE OR REPLACE TABLE `p1422-477909.SANDBOX_POKEMON.pokemon_raw` (
    id INT64,
    name STRING,
    height INT64,
    weight INT64,
    execution_date TIMESTAMP
    )
PARTITION BY DATE(execution_date);