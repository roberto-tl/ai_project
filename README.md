# P0 - PRIMEIRO FLUXO COM LLM

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=FFD43B)](https://www.python.org/) [![DeepSeek](https://img.shields.io/badge/DeepSeek-4D6BFE?style=for-the-badge&logo=deepseek&logoColor=white)](https://www.deepseek.com/) [![GitHub Repo](https://img.shields.io/badge/github-repo-blue?logo=github)](https://github.com/roberto-tl/ai_project)

## Índice

- [Autor](#autor)

- [Problema Escolhido](#problema-escolhido)

- [Usuário ou público](#usuário-ou-público)

- [Justificativa para utilizar um LLM](#justificativa-para-utilizar-um-llm)

- [Funcionamento da solução](#funcionamento-da-solução)

- [Limites do Projeto](#limites-do-projeto)

- [Instalação](#instalação)

- [Configuração do acesso ao LLM escolhido e indicação dos testes reais e simulados](#configuração-do-acesso-ao-llm-escolhido-e-indicação-dos-testes-reais-e-simulados)

- [Execução](#execução)

- [Exemplos de Entrada e Saída](#exemplos-de-entrada-e-saída)

- [Execução dos Testes](#execução-dos-testes)

- [Limitações Conhecidas](#limitações-conhecidas)

- [Link para o vídeo](#link-para-o-vídeo)

- [Reflexão final](#reflexão-final)

## Autor

- [@roberto_leal](https://www.linkedin.com/in/roberto-leal-data-eng/)

## Problema Escolhido  

Para o projeto, o problema escolhido foi voltado para quando há o envio de um texto por extenso, seja pelo próprio usuário ou por terceiros, onde há na verdade a possibilide de criação um check-list daquela demanda.

## Usuário ou público

Tanto para a pessoa que recebe quanto aquela que vai criar a demanda, seja para verificar tarefas,estudos, itens de compras por exemplo, sem a necessidade de fazer isso manualmente.

## Justificativa para utilizar um LLM

A ideia de usar o LLM é de facilitar o usuário em criar um check-list para auxilia-lo. O LLM vem para analisar se aquele texto pode ser entendido como um check-list e assim criá-lo sem que o usuário precise digitar manualmente cada informação.

## Funcionamento da solução

O programa foi escrito utilizando python e foi divido três funções, sendo elas:

- `user_input_func`

- `creating_client`

- `calling_llm`

Além disso, utilizando a biblioteca logger, a execução do programa gerará um arquivo de log para avaliação do status de execução e de possíveis erros e quais foram esses.

## Limites do Projeto

O programa analisa o texto e retorna com um check-list, desde que esse texto tenha tais características, ou seja, um texto que não tenha características de um check-list não será criado.

Também, a inserção de dados é feita somente pelo terminal em formato de texto

## Instalação

Com o comando clone do GIT, o usuário terá acesso aos arquivos necessários para execução do programa.

Importante destacar de que o usuário crie um ambiente virtual (https://docs.python.org/3/library/venv.html) antes de iniciar a instalação para evitar conflitos entre bibliotecas do sistema.

Após clonado e estando dentro do diretório onde estão os arquivos, o usuário deverá  rodar o comando via powersheel ou cmd `pip install -r requirements.txt` para ter acesso a biblioteca necessária para execução do programa.

## Configuração do acesso ao LLM escolhido e indicação dos testes reais e simulados;

O repositório possui dois arquivos:

 - `.env.exemplo`

 - `config.json`

Para conectar ao modelo, será necessário configurar as variáveis de ambiente.

O arquivo .env.exemplo possui duas variáveis:

- `API_KEY=....` 

- `BASE_URL=.... ` 

A função `load_dotenv()` carregará as variáveis e seus valores de forma segura evitando que dados sejam vazados e facilitando a alteração desses dados pelo usuário sem a necessidade de fazê-lo diretamente no programa.

No projeto, na BASE_URL, foi utilizado a URL da API do DEEPSEEK ("https://api.deepseek.com"), mas você poderá utlizar outra que seja compataível com a SDK da OpenAi

O arquivo `config.json` permite que o usuário altere os parâmetros enviados ao LLM sem modificar o código principal (model, effort, max_output_token, stream, temperature e role_system_content).

Para entender melhor como ajustar cada parâmetro, consulte a documentação oficial:

https://api-docs.deepseek.com/api/create-response/

Para o teste real, a API_KEY foi gerada pelo próprio API da DeepSeek (https://platform.deepseek.com/).

Para o teste simulado foi gerado dados "mockados" para testar o algoritmo.

## Execução

Feita a [Instalação](#instalação) das bibliotecas e após dar início ao debug, aparecerá um comando no terminal onde ele deverá inserir um texto. Se o usuário não inserir nenhum valor o programa entrará num loop até que ele digite algum texto.

Se o texto possuir as características indicas no prompt para a criação do check-list, esse será gerado. Caso contrário, o LLM retornará de forma amigável dizendo que aquele texto não possui as características necessárias e dará um exemplo de quais textos são aceitos.

## Exemplos de Entrada e Saída

 - Entrada: `Insert a text to create a checklist: 3 macarrao, 2 leite, ovos, abacaxi, cebola`

 - Saída:

    ☐ 🍝 Macarrão — 3  

    ☐ 🥛 Leite — 2  

    ☐ 🥚 Ovos  

    ☐ 🍍 Abacaxi  

    ☐ 🧅 Cebola

## Execução dos Testes

### Teste real

Com o `.env` e o `config.json` configurados, execute o programa via CMD ou debug pelo `debugger` de seu editor:

```

ai_project_check_list.py

```

Digite um texto e confira se o checklist gerado é impresso no terminal e se a execução foi registrada em `file.log`.

### Testes simulados

Os testes ficam no arquivo `testing_file.py`. Com o ambiente virtual ativo, execute:

```

python -m pytest -v testing_file.py

```

| Teste | O que verifica |
|---|---|
| `test_user_input_repete_ate_receber_texto` | A entrada vazia é rejeitada e o programa pede o texto de novo |
| `test_config_json_le_o_arquivo` | O `config.json` é lido corretamente |
| `test_calling_llm_imprime_resposta_sem_chamar_api` | Os parâmetros enviados ao LLM vêm do config e da entrada do usuário, e a resposta é impressa |
| `test_calling_llm_trata_timeout` | Um timeout da API gera a mensagem de erro adequada |


Resultado obtido:

```

testing_file.py::test_user_input_repete_ate_receber_texto PASSED [ 25%]

testing_file.py::test_config_json_le_o_arquivo PASSED         [ 50%]

testing_file.py::test_calling_llm_imprime_resposta_sem_chamar_api PASSED [ 75%]

testing_file.py::test_calling_llm_trata_timeout PASSED        [100%]

```

## Limitações Conhecidas

O projeto é stateless, ou seja, cada request é única e não nenhum deles será armazenado ou seja, não haverá um histórico delas. 

Caso o limite de token (max_output_token) seja baixo, a resposta gerada será pequena.

## Link para o vídeo

 - [Link Vídeo](https://www.youtube.com/watch?v=SgcrrSyvG_g)

 

## Reflexão final

O projeto, mesmo sendo a porta de entrada, trouxe alguns desafios no que se refere ao conhecimento de uso das APIs de LLM já que certos conceitos ainda são novos mas são de extrema importância.

O programa foi estruturado de forma simples, mas preenchendo as necessidades indicadas no trabalho mas que ainda serão evoluída
