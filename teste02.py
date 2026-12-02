# ============================================================
# RELATÓRIO DE DESEMPENHO DE VENDAS
# Biblioteca: ReportLab (Platypus)
#
# Instalação:
# pip install reportlab
#
# O relatório contém:
# 1. Título e subtítulo
# 2. Resumo executivo
# 3. Tabela de indicadores (KPIs)
# 4. Gráfico de faturamento mensal
# 5. Análise de desempenho por segmento
# ============================================================


# ------------------------------------------------------------
# 1. IMPORTAÇÃO DAS BIBLIOTECAS
# ------------------------------------------------------------

# Elementos básicos para construir o relatório
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    KeepTogether
)

# Estilos de texto
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

# Cores
from reportlab.lib import colors

# Configurações da página
from reportlab.lib.pagesizes import A4
from reportlab.lib.enums import TA_LEFT, TA_CENTER

# Elementos gráficos para construir o gráfico manualmente
from reportlab.graphics.shapes import (
    Drawing,
    Line,
    String,
    Circle,
    Polygon
)


# ------------------------------------------------------------
# 2. CRIAÇÃO DO DOCUMENTO
# ------------------------------------------------------------

# Define o nome do arquivo PDF e o tamanho da página
documento = SimpleDocTemplate(
    "relatorio_vendas.pdf",
    pagesize=A4,
    rightMargin=50,
    leftMargin=50,
    topMargin=45,
    bottomMargin=45
)

# Lista que armazenará todos os elementos do relatório
elementos = []


# ------------------------------------------------------------
# 3. CONFIGURAÇÃO DOS ESTILOS
# ------------------------------------------------------------

# Carrega os estilos básicos do ReportLab
estilos = getSampleStyleSheet()

# Estilo do título principal
estilos.add(ParagraphStyle(
    name="TituloRelatorio",
    parent=estilos["Title"],
    fontName="Helvetica-Bold",
    fontSize=23,
    leading=28,
    alignment=TA_LEFT,
    textColor=colors.HexColor("#222222"),
    spaceAfter=8
))

# Estilo do subtítulo
estilos.add(ParagraphStyle(
    name="Subtitulo",
    parent=estilos["Normal"],
    fontName="Helvetica-Oblique",
    fontSize=11,
    textColor=colors.HexColor("#555555"),
    spaceAfter=18
))

# Estilo dos títulos das seções
estilos.add(ParagraphStyle(
    name="Secao",
    parent=estilos["Heading2"],
    fontName="Helvetica-Bold",
    fontSize=15,
    leading=19,
    textColor=colors.HexColor("#333333"),
    spaceBefore=12,
    spaceAfter=8
))

# Estilo dos parágrafos
estilos.add(ParagraphStyle(
    name="Texto",
    parent=estilos["BodyText"],
    fontName="Helvetica",
    fontSize=10,
    leading=14,
    alignment=TA_LEFT,
    spaceAfter=10
))


# ------------------------------------------------------------
# 4. TÍTULO E SUBTÍTULO
# ------------------------------------------------------------

# Paragraph permite inserir textos formatados no PDF
elementos.append(Paragraph(
    "Relatório de Desempenho de Vendas - 4º Trimestre de 2024",
    estilos["TituloRelatorio"]
))

elementos.append(Paragraph(
    "Outubro a Dezembro de 2024 | Preparado para a Diretoria Executiva",
    estilos["Subtitulo"]
))


# ------------------------------------------------------------
# 5. RESUMO EXECUTIVO
# ------------------------------------------------------------

elementos.append(Paragraph(
    "Resumo Executivo",
    estilos["Secao"]
))

# Texto explicativo do relatório
resumo = """
O quarto trimestre de 2024 apresentou resultados positivos,
com faturamento de R$ 2,8 milhões, representando um crescimento
de 18% em relação ao terceiro trimestre.

Foram fechados 47 negócios, com valor médio de R$ 59.500.
O segmento empresarial foi o principal responsável pelo
crescimento, representando 62% do faturamento total.

O ciclo médio de vendas também apresentou melhora, passando
de 46 para 38 dias. Entretanto, a taxa de conversão do segmento
de pequenas e médias empresas caiu de 24% para 19%, indicando
a necessidade de atenção estratégica no próximo trimestre.
"""

elementos.append(Paragraph(resumo, estilos["Texto"]))


# ------------------------------------------------------------
# 6. TABELA DE INDICADORES (KPIs)
# ------------------------------------------------------------

elementos.append(Paragraph(
    "Principais Indicadores de Desempenho",
    estilos["Secao"]
))

# Dados da tabela
# A primeira linha representa o cabeçalho
dados_tabela = [
    ["Indicador", "4º Trimestre 2024", "3º Trimestre 2024"],
    ["Faturamento Total", "R$ 2,80 milhões", "R$ 2,37 milhões"],
    ["Taxa de Crescimento", "+18%", "—"],
    ["Negócios Fechados", "47", "42"],
    ["Valor Médio por Negócio", "R$ 59.500", "R$ 56.400"],
    ["Ciclo Médio de Vendas", "38 dias", "46 dias"]
]

# Cria a tabela e define a largura das colunas
tabela = Table(
    dados_tabela,
    colWidths=[190, 150, 150]
)

# Configura a aparência da tabela
tabela.setStyle(TableStyle([

    # Cabeçalho
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#EEEEEE")),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

    # Conteúdo
    ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
    ("FONTSIZE", (0, 0), (-1, -1), 10),

    # Alinhamento
    ("ALIGN", (1, 0), (-1, -1), "CENTER"),
    ("ALIGN", (0, 0), (0, -1), "LEFT"),

    # Espaçamento interno
    ("TOPPADDING", (0, 0), (-1, -1), 7),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),

    # Linhas divisórias
    ("LINEBELOW", (0, 0), (-1, 0), 1, colors.black),
    ("LINEBELOW", (0, 1), (-1, -1), 0.5, colors.lightgrey),

    # Destaca o faturamento do trimestre atual
    ("TEXTCOLOR", (1, 1), (1, 1), colors.HexColor("#365F85")),

    # Destaca o crescimento
    ("TEXTCOLOR", (1, 2), (1, 2), colors.HexColor("#365F85")),

    # Destaca a melhoria no ciclo de vendas
    ("TEXTCOLOR", (1, 5), (1, 5), colors.HexColor("#365F85")),

]))

# Adiciona a tabela ao relatório
elementos.append(tabela)

# Espaçamento entre a tabela e a próxima seção
elementos.append(Spacer(1, 30))


# ------------------------------------------------------------
# 7. DESEMPENHO DO FATURAMENTO POR MÊS
# ------------------------------------------------------------

elementos.append(Paragraph(
    "Desempenho do Faturamento por Mês",
    estilos["Secao"]
))

texto_grafico = """
O quarto trimestre apresentou crescimento contínuo no faturamento
mensal. Outubro registrou R$ 850 mil, seguido por R$ 920 mil em
novembro. Dezembro encerrou o período com R$ 1,03 milhão,
representando o melhor resultado do trimestre.
"""

elementos.append(Paragraph(texto_grafico, estilos["Texto"]))


# ------------------------------------------------------------
# 8. CONSTRUÇÃO DO GRÁFICO
# ------------------------------------------------------------

# Cria uma área de desenho para o gráfico
grafico = Drawing(450, 240)

# Dados do gráfico
meses = ["Outubro", "Novembro", "Dezembro"]

# Valores em milhares de reais
faturamento = [850, 920, 1030]

# Configurações da área do gráfico
x_inicio = 55
x_final = 420

y_inicio = 35
y_final = 200

# Valor mínimo e máximo do eixo vertical
valor_minimo = 750
valor_maximo = 1100

# Calcula a distância entre os pontos no eixo horizontal
distancia_x = (x_final - x_inicio) / (len(meses) - 1)

# Armazena as coordenadas dos pontos
pontos = []

# Percorre os valores para calcular suas posições
for i, valor in enumerate(faturamento):

    # Calcula a posição horizontal
    x = x_inicio + (i * distancia_x)

    # Calcula a posição vertical proporcional ao faturamento
    y = y_inicio + (
        (valor - valor_minimo) /
        (valor_maximo - valor_minimo)
    ) * (y_final - y_inicio)

    # Guarda as coordenadas
    pontos.append((x, y))


# ------------------------------------------------------------
# 8.1. LINHAS HORIZONTAIS DO GRÁFICO
# ------------------------------------------------------------

# Desenha as linhas de referência do eixo vertical
for valor in range(750, 1101, 50):

    # Calcula a posição vertical da linha
    y = y_inicio + (
        (valor - valor_minimo) /
        (valor_maximo - valor_minimo)
    ) * (y_final - y_inicio)

    # Desenha a linha horizontal
    grafico.add(Line(
        x_inicio,
        y,
        x_final,
        y,
        strokeColor=colors.HexColor("#DDDDDD"),
        strokeWidth=0.5
    ))

    # Adiciona o valor ao lado do eixo
    grafico.add(String(
        25,
        y - 3,
        str(valor),
        fontSize=9,
        textAnchor="end",
        fillColor=colors.HexColor("#555555")
    ))


# ------------------------------------------------------------
# 8.2. ÁREA PREENCHIDA ABAIXO DA LINHA
# ------------------------------------------------------------

# Cria um polígono ligando os pontos do gráfico à base
area = Polygon(
    [
        x_inicio, y_inicio,
        pontos[0][0], pontos[0][1],
        pontos[1][0], pontos[1][1],
        pontos[2][0], pontos[2][1],
        x_final, y_inicio
    ],
    fillColor=colors.HexColor("#D6DFE9"),
    strokeColor=None
)

grafico.add(area)


# ------------------------------------------------------------
# 8.3. LINHA QUE CONECTA OS PONTOS
# ------------------------------------------------------------

# Percorre os pontos e conecta cada um ao próximo
for i in range(len(pontos) - 1):

    x1, y1 = pontos[i]
    x2, y2 = pontos[i + 1]

    grafico.add(Line(
        x1, y1,
        x2, y2,
        strokeColor=colors.HexColor("#365F85"),
        strokeWidth=3
    ))


# ------------------------------------------------------------
# 8.4. MARCADORES E VALORES DO FATURAMENTO
# ------------------------------------------------------------

for i, (x, y) in enumerate(pontos):

    # Desenha um círculo em cada ponto
    grafico.add(Circle(
        x,
        y,
        4,
        fillColor=colors.HexColor("#365F85"),
        strokeColor=colors.HexColor("#365F85")
    ))

    # Exibe o valor acima do ponto
    grafico.add(String(
        x,
        y + 12,
        f"R${faturamento[i]}K",
        fontSize=9,
        fontName="Helvetica-Bold",
        textAnchor="middle",
        fillColor=colors.HexColor("#222222")
    ))

    # Exibe o nome do mês abaixo do gráfico
    grafico.add(String(
        x,
        18,
        meses[i],
        fontSize=10,
        textAnchor="middle",
        fillColor=colors.HexColor("#333333")
    ))


# ------------------------------------------------------------
# 8.5. TÍTULO DO EIXO VERTICAL
# ------------------------------------------------------------

grafico.add(String(
    5,
    115,
    "Faturamento (R$ mil)",
    fontSize=10,
    fontName="Helvetica-Bold",
    fillColor=colors.HexColor("#333333")
))

# Adiciona o gráfico completo ao relatório
elementos.append(grafico)


# ------------------------------------------------------------
# 9. ANÁLISE DE DESEMPENHO POR SEGMENTO
# ------------------------------------------------------------

elementos.append(Spacer(1, 20))

elementos.append(Paragraph(
    "Análise de Desempenho por Segmento",
    estilos["Secao"]
))

# Texto da análise
analise = """
O segmento empresarial apresentou o maior faturamento do trimestre,
contribuindo com R$ 1,74 milhão, equivalente a 62% do total.

O segmento de mercado intermediário gerou R$ 728 mil (26%),
enquanto o segmento de pequenas e médias empresas contribuiu
com R$ 336 mil (12%).

A distribuição demonstra uma concentração das vendas em clientes
empresariais. Embora essa estratégia tenha contribuído para o
crescimento, é importante acompanhar a saúde do segmento de
pequenas e médias empresas e avaliar a distribuição de recursos
comerciais.
"""

elementos.append(Paragraph(analise, estilos["Texto"]))


# ------------------------------------------------------------
# 10. GERAÇÃO DO ARQUIVO PDF
# ------------------------------------------------------------

# build() recebe a lista de elementos e monta o documento
documento.build(elementos)

# Ao executar o programa, será criado:
# relatorio_vendas.pdf