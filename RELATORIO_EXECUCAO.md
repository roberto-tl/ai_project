# RELATORIO_EXECUCAO.md

- [Evolução por nível](#evolução-por-nível)

- [Decisões principais](#decisões-principais)

- [Testes e resultados](#testes-e-resultados)

- [Falhas e limitações](#falhas-e-limitações)

- [Uso de IA no desenvolvimento](#uso-de-ia-no-desenvolvimento)

- [Reflexão final](#reflexão-final)

## Evolução por nível

### Nível básico

No nível básico, o projeto chamava a API do LLM desejado sem o uso de funções. O sistema aceitava receber uma entrada `input`, o objeto `client` era criado e a requisição era feita para gerar a resposta.

A `API_KEY` e a `BASE_URL` foram incluídas em um arquivo `.env` e seus valores carregados via `load_dotenv()` e `os.getenv()`.

### Nível Intermediário

Já no nível intermediário, o programa, ao invés de uma lógica solta, passou a ser estruturado em funções.

Foi criado um arquivo `config.json` onde alguns parâmetros, que não precisavam estar no `.env`, foram utilizados para configurar a chamada via API de Responses do LLM escolhido.

Além disso, foi feito o tratamento de possíveis erros utilizando `try/except` para evitar respostas muito técnicas caso aparecesse algum problema no programa.

### Nível Avançado

Já no nível avançado, foi criada a lógica para gerar o arquivo `file.log` para verificar se o programa estava rodando normalmente. Caso não estivesse, o `logger.error` indicava no arquivo em qual momento e qual erro ocorreu para análise e tratamento.

## Decisões principais

Duas decisões foram tomadas para melhorar o projeto: a alteração do tipo de chamada/resposta da API de *completions* para *Responses* e a mudança na forma como as variáveis do arquivo `.env` eram carregadas e tratadas, combinando `load_dotenv` com `Pydantic`.

Na troca para *Responses*, a própria documentação da OpenAI recomenda a migração (https://developers.openai.com/pt-BR/api/docs/guides/migrate-to-responses) por vários motivos, incluindo mais recursos e padronização em relação ao *completions*.

Quanto ao uso do `Pydantic` junto ao carregamento de variáveis com `load_dotenv()`, a decisão foi tomada para ter mais controle sobre a tipagem e a validação dos dados, evitando trabalhar apenas com valores soltos em formato de string sem verificação.

## Testes e resultados

## Testes e resultados

| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |
| :--- | :--- | :--- | :--- |
| Texto sem características de check-list | `[Ex.: texto livre/narrativo sem itens ou demanda de lista]` | Retornar de forma amigável que o texto não tem características de check-list e mostrar exemplo do que é aceito; registrar em `file.log` | `[Preencher com o que o programa retornou e o que saiu no file.log]` |
| Texto com características de check-list | `[Ex.: 3 macarrao, 2 leite, ovos, abacaxi, cebola]` | Gerar e exibir o check-list estruturado no terminal; registrar a execução em `file.log` | `[Preencher com a saída obtida no terminal e o registro no file.log]` |

## Falhas e limitações

Durante os testes com chaves de API inválidas, como o `load_dotenv()` por padrão não sobrescreve variáveis já definidas em `os.environ`, mesmo após corrigir a chave no `.env`, o valor antigo continuava sendo usado até reiniciar o ambiente ou utilizar `load_dotenv(override=True)` (https://pythonresources.com/guides/python-dotenv-vs-pydantic-settings/). Com isso, passei a utilizar a biblioteca `Pydantic` para estruturar e validar melhor os dados de configuração, reduzindo riscos de lidar com valores soltos sem validação e evitando exposição indevida quando aliado a boas práticas no código e nos logs.

## Uso de IA no desenvolvimento

- **Ferramenta utilizada:** Claude e Gemini

- **Tarefa delegada:** geração de arquivo para o teste local e auxílio na documentação

- **Resultado aproveitado:** o código de teste local foi aproveitado na íntegra, e os textos de documentação serviram como base com ajustes

- **Correções ou alterações realizadas:** na documentação, vários pontos foram ajustados para refletir com fidelidade o funcionamento e os arquivos do projeto

- **Forma de verificação:** para o teste local, foi avaliada a documentação de `unittest.mock` e o resultado da execução; na documentação, a verificação foi feita conferindo com os arquivos gerados no projeto

## Reflexão final

O principal ponto foi como criar um programa com foco para outros usuários, bem documentado e que seja de fácil interpretação e utilização. Programas assim permitem *debug* mais simples e evolução sem grandes dificuldades.

A ideia de melhoria no programa é buscar uma lógica mais concisa e menos repetitiva em certos pontos e buscar o máximo desempenho.