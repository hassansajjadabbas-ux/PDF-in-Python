from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import Table,TableStyle


def create_oil_report(path = 'oil_report.pdf') :
    c = canvas.Canvas(filename = path,pagesize = A4)

    width,height = A4
    y = height - 20 *mm

    # =========================
    # HEADER
    # =========================
    c.setFillColor(colors.HexColor("#0B1F33"))
    c.rect(x=0,y=height-40*mm,width=width,height=40*mm,fill=1)

    c.setFillColor(colors.red)
    c.setFont("Helvetica-Bold",24)
    
    c.drawString(20*mm,y,"Daily Oil Production Report")

    c.setFont("Helvetica",12)
    c.setFillColor(colors.white)
    y-=10*mm
    c.drawString(20*mm,y,"Basra South Oil Company")

    # =========================
    # FIELD INFORMATION
    # =========================
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold",15)
    y-=20*mm
    c.drawString(20*mm,y,"Field Information")

    c.setFont("Helvetica",12)
    Info = [("Field Name","Rumalia"),
            ("Production Capacity","1,450,000 BPD"),
            ("Active Wells",327),
            ("Water Injection","45,000 BWBD"),
            ("Gas Production","850 MMSCFD")]
    
    for key,value in Info:
        y -= 10 * mm
        c.setFont("Helvetica-Bold",12)
        c.drawString(25*mm,y,f"{key} :")

        c.setFont("Helvetica",12)
        c.drawString(70*mm,y,f"{value}")

        y-=2*mm

    # =========================
    # STATUS BOX
    # =========================
    #y -=20*mm
    c.setFillColor(colors.HexColor("#F5F1E8"))

    c.roundRect(x =20*mm ,y =y-30*mm ,width =width-40*mm ,height =20*mm ,radius =5 ,fill=1)

    c.setFillColor(colors.HexColor("#1B5E20"))
    c.setFont("Helvetica-Bold",12)
    c.drawString(x = 60*mm,
                 y =y-20*mm ,
                 text="Production Status: Stable")
              
    # =========================
    # TABLE
    # =========================
    #y-=40*mm

    data = [
        ["Well", "Oil Rate", "Water Cut", "Pressure"],
        ["RU-101", "12,500", "18%", "3200 psi"],
        ["RU-102", "15,300", "15%", "3400 psi"],
        ["RU-103", "10,200", "22%", "3000 psi"],
        ["RU-104", "18,000", "10%", "3600 psi"],
        ]
    
    table = Table(data,colWidths=[40*mm, 40*mm, 40*mm, 40*mm])

    #(column,row)
    table.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#0B1F33")),
        ("TEXTCOLOR",(0,0),(-1,0),colors.white),
        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
        ("GRID",(0,0),(-1,-1),1,colors.grey),
        ('BACKGROUND', (0,1), (-1,-1), colors.HexColor("#F9FAFB")),
        ("POTTOMPADDING",(0,0),(-1,0),10),
        ("ALIGN",(0,0),(-1,-1),"CENTER")
    ]))

    table.wrapOn(c,width,height)
    table.drawOn(c,20*mm,y-65*mm)

    c.drawImage(image=r"C:\Users\af center\Desktop\project python\Reportlab python\report_oil\Rum.png",
                x=140*mm,
                y=20*mm,
                width=40*mm,
                height=60*mm,
                mask='auto')


    c.save()

if "main==" "name":
    create_oil_report()