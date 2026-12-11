"""03. Funções de negócio da Iris, sem AgentScope ou modelo.

Lê iris.data na mesma pasta: quatro medidas em cm e a espécie cadastrada.
Fonte: https://archive.ics.uci.edu/dataset/53/iris
"""

from pathlib import Path
import pandas as pd

CAMPOS = ["sepala_cm", "largura_sepala_cm", "petala_cm", "largura_petala_cm"]


def carregar_iris() -> pd.DataFrame:
    """Retorna um DataFrame com medidas e espécie, indexado pelo ID local.

    iris.data não tem cabeçalho. O ID começa em 1 e segue as linhas não vazias.
    A quinta coluna contém a espécie, consultada pela próxima ferramenta.
    """
    caminho = Path(__file__).with_name("iris.data")
    base = pd.read_csv(
        caminho,
        header=None,  # O arquivo não tem cabeçalho: a primeira linha é dado.
        names=CAMPOS + ["especie"],
        dtype={campo: float for campo in CAMPOS},
        encoding="utf-8-sig",
    )
    base.index = range(1, len(base) + 1)  # IDs locais começam em 1.
    base.index.name = "id_amostra"
    base["especie"] = base["especie"].str.replace("Iris-", "", regex=False)
    return base


BASE_IRIS = carregar_iris()


def consultar_amostra(id_amostra: int) -> dict:
    """Retorna as quatro medidas da amostra pelo ID da linha não vazia.

    Args:
        id_amostra (int): Identificador inteiro, de 1 a 150, no arquivo fornecido.
    Returns:
        dict: Comprimento e largura da sépala e da pétala, em cm.
    Raises:
        KeyError: O ID não existe.
    """
    # .loc seleciona o ID e somente as quatro colunas de medidas.
    # A tool continua devolvendo um dict, não um objeto pandas.
    return BASE_IRIS.loc[id_amostra, CAMPOS].to_dict()


def classificar_flor(sepala_cm: float, largura_sepala_cm: float,
                     petala_cm: float, largura_petala_cm: float) -> str:
    """Consulta a espécie cadastrada para medidas exatas da base Iris.

    Args:
        sepala_cm (float): Comprimento da sépala em cm.
        largura_sepala_cm (float): Largura da sépala em cm.
        petala_cm (float): Comprimento da pétala em cm.
        largura_petala_cm (float): Largura da pétala em cm.
    Returns:
        str: Espécie cadastrada: setosa, versicolor ou virginica.
    Raises:
        ValueError: As medidas não correspondem a uma amostra da base.
    """
    medidas = [sepala_cm, largura_sepala_cm, petala_cm, largura_petala_cm]
    mascara = BASE_IRIS[CAMPOS].eq(medidas).all(axis=1)
    especies = BASE_IRIS.loc[mascara, "especie"]
    if especies.empty:
        raise ValueError("Medidas ausentes de iris.data; nenhuma espécie consultada")
    return str(especies.iloc[0])


if __name__ == "__main__":
    print("Amostras lidas:", len(BASE_IRIS))  # 150 no arquivo fornecido.
    id_amostra = 1
    print(f"Amostra ({id_amostra}):", consultar_amostra(id_amostra))
