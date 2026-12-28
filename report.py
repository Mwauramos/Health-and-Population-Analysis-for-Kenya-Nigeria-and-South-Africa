from io import BytesIO
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4

def report(rows):
    buf = BytesIO()
    c = Canvas(buf, pagesize=A4)
    c.setTitle('Africa health systems | World Bank comparison')
    c.setFillColorRGB(.06,.22,.27)
    c.rect(0,715,596,127,fill=1,stroke=0)
    c.setFillColorRGB(1,1,1)
    c.setFont('Helvetica-Bold',11)
    c.drawString(38,802,'HEALTH SYSTEMS    /    COUNTRY COMPARISON')
    c.setFont('Helvetica-Bold',14)
    c.drawString(38,765,rows.indicator.iloc[0])
    c.setFont('Helvetica',10)
    c.drawString(38,739,'World Bank   /   '+rows.code.iloc[0]+'   /   Source updated '+rows.source_updated.iloc[0])
    table = rows.pivot(index='year',columns='country',values='value')
    for n,row in enumerate([['Year', *table.columns],*table.itertuples(name=None)]):
        y = 675-30*n
        if n%2==0:
            c.setFillColorRGB(.92,.96,.96)
            c.rect(34,y-9,526,28,stroke=0,fill=1)
        c.setFillColorRGB(.06,.22,.27)
        c.setFont('Helvetica-Bold' if n==0 else 'Helvetica',11)
        c.drawString(44,y,str(row[0]))
        for j,v in enumerate(row[1:]):
            label = v if not n else ('N/A' if v!=v else f'{v:,.2f}')
            c.drawRightString(235+155*j,y,label)
    c.setFont('Helvetica',10)
    c.drawString(38,153,'N/A means the source returned no value. Published values may include estimates.')
    c.drawString(38,133,'Values rounded to two decimals. Use the CSV for full precision.')
    url='https://data.worldbank.org/indicator/'+rows.code.iloc[0]
    c.drawString(38,103,url)
    c.linkURL(url,(38,98,480,118))
    c.save()
    return buf.getvalue()
