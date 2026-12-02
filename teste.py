
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.units import cm
import pandas as pd

dados = [
    ["produto", "quantidade", "valor_total", "data_venda"],
    ["Notebook", 10, 2500.00, "2026-01-05"],
    ["Mouse", 25, 50.00, "2026-02-02"],
    ["Teclado", 15, 75.00, "2026-03-01"],
    ["Monitor", 8, 1200.00, "2026-01-15"],
    ["Headset", 20, 150.00, "2026-01-22"],
    ["Webcam", 12, 300.00, "2026-01-28"],
    ["Cadeira Gamer", 5, 950.00, "2026-02-05"],
    ["Mousepad", 40, 35.00, "2026-02-12"],
    ["SSD 1TB", 18, 420.00, "2026-02-19"],
    ["Memória RAM 16GB", 14, 280.00, "2026-02-25"],
    ["Placa de Vídeo", 4, 3200.00, "2026-03-04"],
    ["Fonte 650W", 9, 450.00, "2026-03-14"],
    ["Gabinete", 7, 380.00, "2026-03-23"],
]

df = pd.DataFrame(dados[1:], columns=dados[0])

#df = pd.read_csv("vendas.csv");

# Configuração do documento
pdf = SimpleDocTemplate(
    "relatorio_vendas.pdf",
    pagesize=A4,
    rightMargin=2*cm,
    leftMargin=2*cm,
    topMargin=2*cm,
    bottomMargin=2*cm
)

elementos = []
estilos = getSampleStyleSheet()

# Título
titulo = Paragraph(
    "RELATÓRIO DE VENDAS",
    estilos["Title"]
)

elementos.append(titulo)
elementos.append(Spacer(1, 20))

# Indicadores
total_vendas = df["valor_total"].sum()
quantidade = len(df)
ticket_medio = total_vendas / quantidade if quantidade else 0

resumo = f"""
<b>Resumo gerencial</b><br/>
Total vendido: R$ {total_vendas:,.2f}<br/>
Quantidade de vendas: {quantidade}<br/>
Ticket médio: R$ {ticket_medio:,.2f}
"""

elementos.append(
    Paragraph(resumo, estilos["Normal"])
)

elementos.append(Spacer(1, 25))

tabela = Table(dados)

tabela.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("PADDING", (0, 0), (-1, -1), 8),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1),
        [colors.white, colors.whitesmoke])
]))

elementos.append(tabela)

# Gerar arquivo
pdf.build(elementos)

df["data_venda"] = pd.to_datetime(df["data_venda"])

# Gerando as três variáveis com o total de vendas de cada mês
total_janeiro = df[df["data_venda"].dt.month == 1]["valor_total"].sum()
total_fevereiro = df[df["data_venda"].dt.month == 2]["valor_total"].sum()
total_marco = df[df["data_venda"].dt.month == 3]["valor_total"].sum()

print(df)
print(f"\nTotal Janeiro: R$ {total_janeiro:.2f}")
print(f"Total Fevereiro: R$ {total_fevereiro:.2f}")
print(f"Total Março: R$ {total_marco:.2f}")