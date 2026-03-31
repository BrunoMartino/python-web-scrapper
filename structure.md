# Runtime

Python 3.13 com uv manager, uv sync para gerenciar dependencias e uv run main.py para rodar o projeto.

# File Structure 

  ## BD 
    projeto vai usar o SQLite como banco de dados
    ### tabelas e colunas 
          id - primary key
          produto - varchar(255)
          valor - number - currency 
          link - string - text (alguns links podem ser grandes)

  ## Libs 
    BeatifulSoap 
    Pydantic

  ## Arquivos
    main.py - com loop de eventos, carrega consts, direciona páginas, abrir o banco.
    pasta sites -  com americanas.py, mercado.py e steam.py
    pasta database - com arquivo.Sqlite para salvar valores encontrados
    aquivo log.py, principalmente para logs de erro
    schema.py -  para regras do pydantic. 





