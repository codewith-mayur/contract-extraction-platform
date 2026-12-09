# generate ipop contract

#!pip install reportlab
import os, csv
from reportlab.lib.pagesizes import LETTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle


OUT_ROOT='data/reference_ipop_contract'
CONTRACT_DIR=os.path.join(OUT_ROOT,'contracts_new')
EXPECTED=os.path.join(OUT_ROOT,'expected_cis_rates_R.csv')
os.makedirs(CONTRACT_DIR,exist_ok=True)
styles=getSampleStyleSheet()
TITLE=ParagraphStyle('T',parent=styles['Title'],fontName='Helvetica-Bold',fontSize=14,leading=17,spaceAfter=10)
H=ParagraphStyle('H',parent=styles['Heading2'],fontName='Helvetica-Bold',fontSize=10.5,leading=13,spaceBefore=7,spaceAfter=5)
BODY=ParagraphStyle('B',parent=styles['BodyText'],fontName='Helvetica',fontSize=8.2,leading=10.5,spaceAfter=6)
SMALL=ParagraphStyle('S',parent=BODY,fontSize=7.2,leading=9)
PROVIDER='ABC Hospital'; TAX_ID='987654321'; EFFECTIVE_DATE='10/1/19'; LOB='Commercial'
def P(s,style=BODY): return Paragraph(s.replace('\n','<br/>'),style)
def T(data,widths,repeat=1):
    cell=ParagraphStyle('TC',parent=BODY,fontSize=6.8,leading=8.1,spaceAfter=0)
    head=ParagraphStyle('TH',parent=cell,fontName='Helvetica-Bold')
    wrapped=[]
    for r,row in enumerate(data):
        wrapped.append([Paragraph(str(v).replace('&','&amp;'),head if r==0 else cell) for v in row])
    x=Table(wrapped,colWidths=widths,repeatRows=repeat)
    x.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.5,colors.black),('BACKGROUND',(0,0),(-1,0),colors.whitesmoke),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]))
    return x
def footer(canvas,doc):
    canvas.saveState(); canvas.setFont('Helvetica',7); canvas.drawCentredString(LETTER[0]/2,22,f'Page {doc.page}'); canvas.restoreState()
def expected(**kw):
    b={'CIS_CTRCT_ID':'SYN_REF_001','ATTACHMENT_ID':'ATT_REF_001','PROVIDER_NAME':PROVIDER,'TAX_ID':TAX_ID,'EFFECTIVE_FROM_DATE':EFFECTIVE_DATE,'LOB_IND':LOB,'SERVICE_TYPE':'','SERVICES':'','CODES':'','REIMBURSEMENT_AMT':'','REIMBURSEMENT_RATE':'','REIMBURSEMENT_METHODOLOGY':'','METHOD_OF_PAYMENT':'','REVENUE_CD_IND':'N','DRG_CD_IND':'N','CPT_IND':'N','HCPCS_IND':'N','CIS_TYPE':'','AND_OR_OPERATOR':'','MSR_IND':'','EXCLUDE_FROM_TRANSFER_IND':'','EXCLUDE_FROM_STOPLOSS_IND':'','STOPLOSS_AMOUNT':'','STOPLOSS_RATE':'','READMISSION_LANG':'','INTRA_FACILITY_TRANSFER_LANG':'','BILL_TYPE_CD_IND':'N'}
    b.update(kw); return b
rows=[]
story=[
P('Effective 10/1/19',TITLE),P('I. Commercial Reimbursement',H),P('A. Inpatient Hospital Services',H),
P(f"{PROVIDER} agrees to bill and accept as payment in full, the lesser of the rates as set out below or Hospital's billed charges, less any applicable payments and deductibles due from Member for medically necessary covered services provided to all Members."),
P('Inpatient Per Diem/Case Rate Reimbursement',H),P('Hospital agrees that per diem/case rates shall include all related supplies, materials, radiology, laboratory, (technical only), therapies, and drug costs provided and billed by the Hospital.'),
T([['Service','Coding','Rate','Methodology'],['Medical / Surgical','(Rev Codes 100, 101, 110-113, 115, 117, 120-123, 125, 127, 130-133, 135, 137, 140-143, 145, 147, 150-153, 155, 157, 160, 164, 167, 190-199)','$4,585','Per Diem'],['ICU/CCU/PEDS/NICU','(Rev Codes 172-174, 200-214 & 219)','$5,725','Per Diem'],['OB Services','(Includes mother and baby, up to the date of the mothers discharge)','',''],['Vaginal Delivery','DRG 768 796,797,798,805,806,807','$8,618','Case Rate'],['C-Section','DRG 783,784,785,786,787,788','$11,080','Case Rate'],['Boarder Baby','Revenue Codes: (Rev Codes 170, 171 & 179 - after mothers discharge)','$1,034','Per Diem'],['Cardiac Case Rate','DRG 286-287','$24,007','Case Rate'],['Orthopedic Case Rate','DRG 466-470','$24,622','Case Rate'],['Trauma','Revenue Codes 681-684','52.81%','Percent of Charge â?? all inclusive']],[130,260,85,90]),
P('Stop Loss Provision',H),P('For Inpatient Admissions a stop loss provision shall apply. The stop loss will be $125,214.23 in billed charges and the applicable % of charge becomes 36.56% of charges for the entire length of stay.'),P('Stop Loss will apply if calculated total charges more than the eligible amount. Inpatient Carveouts'),P('Prosthetics, Orthotics, Implants, High Cost Drugs, Revenue codes 274-276, 278 and 636. These revenue codes when billed pay at 28.72% of charges.'),
T([['Service','Coding','Rate','Methodology'],['Implants','274-276, 278','28.72','PIA'],['Drugs','636','28.72','PIA']],[130,260,85,90]),PageBreak(),
P('Commercial Reimbursement, continued',H),P('B. Outpatient Hospital Services',H),P(f"{PROVIDER} agrees to bill and accept as payment in full, the lesser of the rates as set out below or Hospital's billed charges, less any applicable co-payments and deductibles due from Member for medically necessary covered services provided to all Members."),
T([['Outpatient','Codes Required','Rate','Method'],['Knee Arthroscopy','CPTs: 29850-29851, 29866-29889','$4,924','Case Rate'],['MRI/MRA','Revenue Codes 610, 611, 612, 619','$1,909','Per Unit of Service'],['CT','Revenue Codes 350, 351, 352, 359','$1,138','Per Unit of Service'],['Emergency Department ER Level I','(Rev Code 450, 451, 452, 459 and HCPC\'s in (099281,0G0380)','$369','Flat Fee'],['Emergency Department ER Level II','(Rev Code 450, 451, 452, 459 and HCPC\'s in (099282,0G0381)','$985','Flat Fee'],['Emergency Department ER Level III','(Rev Code 450, 451, 452, 459 and HCPC\'s in (099283,0G0382)','$1,847','Flat Fee'],['Emergency Department ER Level IV','(Rev Code 450, 451, 452, 459 and HCPC\'s in (099284,0G0383)','$3,818','Flat Fee'],['Emergency Department ER Level V','(Rev Code 450, 451, 452, 459 and HCPC\'s in (099285,099291,099292,0G0384)','47.54%','Percent of Charge'],['Mammography','(Rev Code 401 and HCPCs between 0G0202-0G0206 or 077055-077059)','$221','Per Unit of Service'],['Ultrasound','Revenue Code 402','$493','Per Unit of Service']],[145,270,75,90]),
P('All Emergency Room services will be reimbursed as outlined above. In the event an MRI/MRA, CT Scan, ultrasound or mammography is provided during an Emergency Room visit, the facility will receive MRI/MRA/Ultrasound, CT and Mammography in addition to the Emergency Room rate. The OP default will not be allowed in addition to ER services.'),P('CT Scan, Ultrasound, Mammography and MRI/MRA rates if billed without an ER visit will allow in addition to other services reimbursed at the OP default.'),P("ASC Groupers- Based on ABC's 1-9 Grouping Methodology. All services will be paid as a case rate. Implants and drugs will be allowed as pass through costs. Multiple procedure logic is 100% for the primary procedure and 0% for each subsequent procedure."),P('ABC ASC Grouper Schedule with Rev codes: 360-362, 367, 369, 490, 499, 750',H),
T([['Services','Case Rate'],['Grouper 1','$6,432'],['Grouper 2','$4,678'],['Grouper 3','$7,764'],['Grouper 4','$9,300'],['Grouper 5','$12,767'],['Grouper 6','$19,377'],['Grouper 7','$13,758'],['Grouper 8','$5,480'],['Grouper 9','$9,857'],['Unlisted','$14,717']],[220,120]),PageBreak(),
P('Commercial Reimbursement, continued',H),P(f'For all other commercial outpatient services not set out above, {PROVIDER} agrees to accept as payment in full 47.54% of Hospital\'s standard billed charges, less any applicable co-payments and deductibles due from Members, for Covered Services provided to all Members.'),P('Outpatient Carveouts',H),P('Prosthetics, Orthotics, Implants, High Cost Drugs, Revenue codes 274-276, 278 and 636. These revenue codes when billed pay at 28.72% of charges.'),T([['Service','Coding','Rate','Methodology'],['Implants','274-276, 278','28.72','PIA'],['Drugs','636','28.72','PIA']],[130,260,85,90]),P('C. POC/Stoploss/Carveouts Adjustments:',H),P('Offsets to Chargemaster (CDM) Increase',H),P('In the event that Hospital establishes a rate increase for its usual and customary charges, Hospital agrees that while this Agreement is in effect, Hospital shall discount these rates to ABC so that no higher payment shall be paid by ABC than it would have paid had such rate increase not been implemented. Hospital agrees to notify ABC in writing of the date and amount of any increase in its usual and customary charges no later than thirty (30) days prior to the effective date of the increase.'),Spacer(1,80),P('Remainder of page intentionally left blank.',SMALL)]

pdf=os.path.join(CONTRACT_DIR,'SYN_REF_001_reference_style.pdf')
SimpleDocTemplate(pdf,pagesize=LETTER,rightMargin=36,leftMargin=36,topMargin=36,bottomMargin=34).build(story,onFirstPage=footer,onLaterPages=footer)

def add(**kw): rows.append(expected(**kw))
# MOP is intentionally derived from the lesser-of language; identifiers do not appear in PDF.
add(SERVICE_TYPE='Inpatient',SERVICES='Medical / Surgical',CODES='100,101,110-113,115,117,120-123,125,127,130-133,135,137,140-143,145,147,150-153,155,157,160,164,167,190-199',REIMBURSEMENT_AMT='4585',REIMBURSEMENT_METHODOLOGY='Per Diem',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y')
add(SERVICE_TYPE='Inpatient',SERVICES='ICU/CCU/PEDS/NICU',CODES='172-174,200-214,219',REIMBURSEMENT_AMT='5725',REIMBURSEMENT_METHODOLOGY='Per Diem',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y')
add(SERVICE_TYPE='Inpatient',SERVICES='Vaginal Delivery',CODES='768,796,797,798,805,806,807',REIMBURSEMENT_AMT='8618',REIMBURSEMENT_METHODOLOGY='Case Rate',METHOD_OF_PAYMENT='N02',DRG_CD_IND='Y')
add(SERVICE_TYPE='Inpatient',SERVICES='C-Section',CODES='783,784,785,786,787,788',REIMBURSEMENT_AMT='11080',REIMBURSEMENT_METHODOLOGY='Case Rate',METHOD_OF_PAYMENT='N02',DRG_CD_IND='Y')
add(SERVICE_TYPE='Inpatient',SERVICES='Boarder Baby',CODES='170,171,179',REIMBURSEMENT_AMT='1034',REIMBURSEMENT_METHODOLOGY='Per Diem',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y')
add(SERVICE_TYPE='Inpatient',SERVICES='Cardiac Case Rate',CODES='286-287',REIMBURSEMENT_AMT='24007',REIMBURSEMENT_METHODOLOGY='Case Rate',METHOD_OF_PAYMENT='N02',DRG_CD_IND='Y')
add(SERVICE_TYPE='Inpatient',SERVICES='Orthopedic Case Rate',CODES='466-470',REIMBURSEMENT_AMT='24622',REIMBURSEMENT_METHODOLOGY='Case Rate',METHOD_OF_PAYMENT='N02',DRG_CD_IND='Y')
add(SERVICE_TYPE='Inpatient',SERVICES='Trauma',CODES='681-684',REIMBURSEMENT_RATE='52.81%',REIMBURSEMENT_METHODOLOGY='Percent of Charge - all inclusive',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y')
add(SERVICE_TYPE='Inpatient Carveout',SERVICES='Implants',CODES='274-276,278',REIMBURSEMENT_RATE='28.72%',REIMBURSEMENT_METHODOLOGY='PIA',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y',EXCLUDE_FROM_STOPLOSS_IND='Y',STOPLOSS_AMOUNT='125214.23',STOPLOSS_RATE='36.56%')
add(SERVICE_TYPE='Inpatient Carveout',SERVICES='Drugs',CODES='636',REIMBURSEMENT_RATE='28.72%',REIMBURSEMENT_METHODOLOGY='PIA',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y',EXCLUDE_FROM_STOPLOSS_IND='Y',STOPLOSS_AMOUNT='125214.23',STOPLOSS_RATE='36.56%')
add(SERVICE_TYPE='Outpatient',SERVICES='Knee Arthroscopy',CODES='29850-29851,29866-29889',REIMBURSEMENT_AMT='4924',REIMBURSEMENT_METHODOLOGY='Case Rate',METHOD_OF_PAYMENT='N02',CPT_IND='Y')
add(SERVICE_TYPE='Outpatient',SERVICES='MRI/MRA',CODES='610,611,612,619',REIMBURSEMENT_AMT='1909',REIMBURSEMENT_METHODOLOGY='Per Unit of Service',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y')
add(SERVICE_TYPE='Outpatient',SERVICES='CT',CODES='350,351,352,359',REIMBURSEMENT_AMT='1138',REIMBURSEMENT_METHODOLOGY='Per Unit of Service',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y')
for lvl,code,amt,hcpc in [('ER Level I','450,451,452,459','369','099281,0G0380'),('ER Level II','450,451,452,459','985','099282,0G0381'),('ER Level III','450,451,452,459','1847','099283,0G0382'),('ER Level IV','450,451,452,459','3818','099284,0G0383')]:
    add(SERVICE_TYPE='Outpatient',SERVICES='Emergency Department '+lvl,CODES=f'Revenue {code}; HCPCS {hcpc}',REIMBURSEMENT_AMT=amt,REIMBURSEMENT_METHODOLOGY='Flat Fee',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y',HCPCS_IND='Y')
add(SERVICE_TYPE='Outpatient',SERVICES='Emergency Department ER Level V',CODES='450,451,452,459;099285,099291,099292,0G0384',REIMBURSEMENT_RATE='47.54%',REIMBURSEMENT_METHODOLOGY='Percent of Charge',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y',HCPCS_IND='Y')
add(SERVICE_TYPE='Outpatient',SERVICES='Mammography',CODES='401;0G0202-0G0206;077055-077059',REIMBURSEMENT_AMT='221',REIMBURSEMENT_METHODOLOGY='Per Unit of Service',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y',HCPCS_IND='Y')
add(SERVICE_TYPE='Outpatient',SERVICES='Ultrasound',CODES='402',REIMBURSEMENT_AMT='493',REIMBURSEMENT_METHODOLOGY='Per Unit of Service',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y')
for g,amt in [('Grouper 1','6432'),('Grouper 2','4678'),('Grouper 3','7764'),('Grouper 4','9300'),('Grouper 5','12767'),('Grouper 6','19377'),('Grouper 7','13758'),('Grouper 8','5480'),('Grouper 9','9857'),('Unlisted','14717')]:
    add(SERVICE_TYPE='ASC',SERVICES=g,CODES='360-362,367,369,490,499,750',REIMBURSEMENT_AMT=amt,REIMBURSEMENT_METHODOLOGY='Case Rate',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y')
add(SERVICE_TYPE='Outpatient Carveout',SERVICES='Implants',CODES='274-276,278',REIMBURSEMENT_RATE='28.72%',REIMBURSEMENT_METHODOLOGY='PIA',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y')
add(SERVICE_TYPE='Outpatient Carveout',SERVICES='Drugs',CODES='636',REIMBURSEMENT_RATE='28.72%',REIMBURSEMENT_METHODOLOGY='PIA',METHOD_OF_PAYMENT='N02',REVENUE_CD_IND='Y')
with open(EXPECTED,'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(pdf); print(EXPECTED); print('rows',len(rows))

