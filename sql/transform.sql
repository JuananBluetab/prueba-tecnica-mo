MERGE `INTEGRATION.integration_prueba_tecnica` T
USING (
    SELECT DISTINCT
        id AS pokemon_id,
        UPPER(name) AS name_des,
        COALESCE(height,0) AS height_num,
        COALESCE(weight,0) AS weight_num,
        execution_date
    FROM `SANDBOX_POKEMON.pokemon_raw`
    WHERE execution_date = (SELECT MAX(execution_date) FROM `SANDBOX_POKEMON.pokemon_raw`)
) S
ON T.pokemon_id = S.pokemon_id
WHEN MATCHED THEN
  UPDATE SET
    name_des = S.name_des,
    height_num = S.height_num,
    weight_num = S.weight_num,
    execution_date = S.execution_date,
    transform_date = CURRENT_TIMESTAMP()  -- hora UTC de la ejecución del merge
WHEN NOT MATCHED THEN
  INSERT (pokemon_id, name_des, height_num, weight_num, execution_date, transform_date)
  VALUES (S.pokemon_id, S.name_des, S.height_num, S.weight_num, S.execution_date, CURRENT_TIMESTAMP());