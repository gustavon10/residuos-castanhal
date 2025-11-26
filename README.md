# Residuos de Castanhal
<br>

![residuos de Castanhal](./output/destino_lixo_castanhal.png)

Este projeto é uma aplicação Python desenvolvida como parte de uma tarefa solicitada pela **L'antro (Laboratório de Antropização)**. Ele utiliza as bibliotecas `pandas`, `sidrapy` e `matplotlib.pyplot` para analisar e visualizar dados sobre o destino do lixo no município de Castanhal-PA.

## 💻 Pré-requisitos

Antes de começar, verifique se você atendeu aos seguintes requisitos:

- `Docker`: Para criar e executar o contêiner.
    - [Instruçôes de instalação do Docker](https://docs.docker.com/get-started/get-docker/)
- `Git` (opcional): Para clonar o repositório do projeto
    - [Instruções de instalação do Git](https://git-scm.com/install/windows)

## 🚀 Comandos para Rodar o Projeto

Siga os passos abaixo para executar o projeto:

1. **Clonar o Repositório**

Se ainda não tiver o repositório clonado, use o comando abaixo para cloná-lo:

```
git clone https://github.com/gustavon10/residuos-castanhal.git
```

2. **Construir a Imagem Docker**

No diretório raiz do projeto, execute o seguinte comando para construir a imagem Docker:

```
docker image build -t residuos-castanhal .
```

3. **Executar o Contêiner**

Execute o contêiner com o seguinte comando:

```
docker container run --rm -v $(pwd)/output:/app/output residuos-castanhal
```

4. **Verificar o Gráfico Gerado**

Após a execução, o gráfico será salvo no diretório `output` com o nome `destino_lixo_castanhal.png`. Você pode abrir o arquivo para visualizar o resultado.
